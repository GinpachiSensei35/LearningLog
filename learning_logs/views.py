from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Topic, Entry
from .forms import TopicForm, EntryForm


def index(request):
    return render(request, 'learning_logs/index.html')


@login_required
def topics(request):
    user_topics = Topic.objects.filter(
        owner=request.user
    ).order_by('date_added')

    return render(
        request,
        'learning_logs/topics.html',
        {'topics': user_topics},
    )


@login_required
def topic(request, topic_id):
    current_topic = get_object_or_404(
        Topic,
        id=topic_id,
        owner=request.user,
    )

    entries = current_topic.entry_set.order_by('-date_added')

    return render(
        request,
        'learning_logs/topic.html',
        {'topic': current_topic, 'entries': entries},
    )


@login_required
def new_topic(request):
    if request.method == 'POST':
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic_object = form.save(commit=False)
            new_topic_object.owner = request.user
            new_topic_object.save()
            return redirect('learning_logs:topics')
    else:
        form = TopicForm()

    return render(
        request,
        'learning_logs/new_topic.html',
        {'form': form},
    )


@login_required
def new_entry(request, topic_id):
    current_topic = get_object_or_404(
        Topic,
        id=topic_id,
        owner=request.user,
    )

    if request.method == 'POST':
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry_object = form.save(commit=False)
            new_entry_object.topic = current_topic
            new_entry_object.save()
            return redirect(
                'learning_logs:topic',
                topic_id=current_topic.id,
            )
    else:
        form = EntryForm()

    return render(
        request,
        'learning_logs/new_entry.html',
        {'topic': current_topic, 'form': form},
    )


@login_required
def edit_entry(request, entry_id):
    entry = get_object_or_404(
        Entry,
        id=entry_id,
        topic__owner=request.user,
    )
    current_topic = entry.topic

    if request.method == 'POST':
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect(
                'learning_logs:topic',
                topic_id=current_topic.id,
            )
    else:
        form = EntryForm(instance=entry)

    return render(
        request,
        'learning_logs/edit_entry.html',
        {'entry': entry, 'topic': current_topic, 'form': form},
    )
