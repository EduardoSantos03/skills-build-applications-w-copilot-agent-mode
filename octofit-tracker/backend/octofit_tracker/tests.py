from django.test import TestCase
from .models import Team, User, Activity, Workout, Leaderboard

class ModelSmokeTest(TestCase):
    def setUp(self):
        self.team = Team.objects.create(name='Test Team')
        self.user = User.objects.create_user(username='test', email='test@test.com', password='test', team=self.team)
        self.workout = Workout.objects.create(name='W1', description='desc', team=self.team)
        self.activity = Activity.objects.create(user=self.user, type='run', duration=10, calories=100)
        self.leaderboard = Leaderboard.objects.create(user=self.user, score=123)

    def test_team(self):
        self.assertEqual(str(self.team), 'Test Team')
    def test_user(self):
        self.assertEqual(self.user.email, 'test@test.com')
    def test_activity(self):
        self.assertEqual(self.activity.type, 'run')
    def test_workout(self):
        self.assertEqual(self.workout.name, 'W1')
    def test_leaderboard(self):
        self.assertEqual(self.leaderboard.score, 123)
