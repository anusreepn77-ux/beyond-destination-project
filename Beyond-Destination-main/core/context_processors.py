from django.db.models import Q

from .models import BuddyMessage, GuideMessage


def get_unread_message_count(user):
    """Return total unread guide and buddy messages for an authenticated user."""
    if not user or not user.is_authenticated:
        return 0
    guide_unread = (
        GuideMessage.objects.filter(
            Q(booking__user=user) | Q(booking__assigned_guide__user=user),
            is_read=False,
        )
        .exclude(sender=user)
        .distinct()
        .count()
    )
    buddy_unread = BuddyMessage.objects.filter(recipient=user, is_read=False).count()
    return guide_unread + buddy_unread


def unread_messages_count(request):
    """Inject unread_message_count into all templates for the navbar badge."""
    return {"unread_message_count": get_unread_message_count(getattr(request, "user", None))}
