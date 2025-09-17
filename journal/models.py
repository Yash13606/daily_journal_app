from django.db import models
from django.utils import timezone


class JournalEntry(models.Model):
    """Model representing a journal entry."""
    title = models.CharField(max_length=200, help_text="Enter a title for your journal entry")
    content = models.TextField(help_text="Write your thoughts here...")
    date_created = models.DateTimeField(default=timezone.now, help_text="Date when the entry was created")
    date_updated = models.DateTimeField(auto_now=True, help_text="Date when the entry was last updated")

    class Meta:
        ordering = ['-date_created']  # Most recent entries first
        verbose_name_plural = "Journal Entries"

    def __str__(self):
        return self.title

    def get_short_content(self):
        """Return first 100 characters of content for preview."""
        if len(self.content) > 100:
            return self.content[:100] + "..."
        return self.content
