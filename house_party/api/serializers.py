from rest_framework import serializers
from .models import Room

class RoomSerializer(serializers.ModelSerializer):
    # never include 'host': it is the host's session key, which works as their login
    class Meta:
        model = Room
        fields = ('id', 'code', 'guest_can_pause',
                  'votes_to_skip', 'created_at')

class CreateRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ('guest_can_pause', 'votes_to_skip')
        extra_kwargs = {'votes_to_skip': {'min_value': 1}}

class UpdateRoomSerializer(serializers.ModelSerializer):
    code = serializers.CharField(validators=[])

    class Meta:
        model = Room
        fields = ('guest_can_pause', 'votes_to_skip', 'code')
        extra_kwargs = {'votes_to_skip': {'min_value': 1}}
