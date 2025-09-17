from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import JournalEntry
from .forms import JournalEntryForm


def entry_list(request):
    """View to display all journal entries."""
    entries = JournalEntry.objects.all()
    return render(request, 'journal/entry_list.html', {'entries': entries})


def entry_detail(request, pk):
    """View to display a single journal entry."""
    entry = get_object_or_404(JournalEntry, pk=pk)
    return render(request, 'journal/entry_detail.html', {'entry': entry})


def entry_create(request):
    """View to create a new journal entry."""
    if request.method == 'POST':
        form = JournalEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f'Journal entry "{entry.title}" created successfully!')
            return redirect('entry_detail', pk=entry.pk)
    else:
        form = JournalEntryForm()
    
    return render(request, 'journal/entry_form.html', {
        'form': form,
        'title': 'Create New Entry',
        'submit_text': 'Create Entry'
    })


def entry_edit(request, pk):
    """View to edit an existing journal entry."""
    entry = get_object_or_404(JournalEntry, pk=pk)
    
    if request.method == 'POST':
        form = JournalEntryForm(request.POST, instance=entry)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f'Journal entry "{entry.title}" updated successfully!')
            return redirect('entry_detail', pk=entry.pk)
    else:
        form = JournalEntryForm(instance=entry)
    
    return render(request, 'journal/entry_form.html', {
        'form': form,
        'entry': entry,
        'title': 'Edit Entry',
        'submit_text': 'Update Entry'
    })


def entry_delete(request, pk):
    """View to delete a journal entry."""
    entry = get_object_or_404(JournalEntry, pk=pk)
    
    if request.method == 'POST':
        entry_title = entry.title
        entry.delete()
        messages.success(request, f'Journal entry "{entry_title}" deleted successfully!')
        return redirect('entry_list')
    
    return render(request, 'journal/entry_confirm_delete.html', {'entry': entry})
