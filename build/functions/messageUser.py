#TO USE FUNCTION
#if request.method == "POST":
#        messageRequest = request.POST.get("requestMessage")

#        group, error = get_or_create_group(profile, messageRequest)

#        if error:
#            return HttpResponse(error, status=404)

#        return redirect('messageGroup', group_id=group.id)


#HTML
#<div>
#    <p>{{ user.user.username }}</p>
#    <form method="post">
#        {% csrf_token %}
#        <input type="hidden" name="requestMessage" value="{{ user.id }}">
#        <button type="submit">Send</button>
#    </form>
#</div>


from application.models import UserProfile, MessageGroup
from django.db.models import Count

def get_or_create_group(current_profile, other_user_id):
    try:
        user_to_add = UserProfile.objects.get(id=other_user_id)
    except UserProfile.DoesNotExist:
        return None, "User not found"

    existing_groups = MessageGroup.objects.annotate(
        num_users=Count('users')
    ).filter(
        num_users=2,
        users=current_profile
    ).filter(
        users=user_to_add
    )

    if existing_groups.exists():
        return existing_groups.first(), None

    new_group = MessageGroup.objects.create()
    new_group.users.add(current_profile, user_to_add)

    return new_group, None