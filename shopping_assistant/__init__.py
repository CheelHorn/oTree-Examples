import random, time, json

from matplotlib.dviread import Page

from otree.api import *

choices_7 = [
    [1, 'Strongly Disagree'],
    [2, 'Disagree'],
    [3, 'Somewhat Disagree'],
    [4, 'Neutral'],
    [5, 'Somewhat Agree'],
    [6, 'Agree'],
    [7, 'Strongly Agree'],
]

class C(BaseConstants):
    NAME_IN_URL = 'shopping_assistant'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):

    survey_id = models.StringField()

    agree_privacypolicy = models.BooleanField(
        label='''I have read the Privacy Policy and agree to participate.''',
        widget=widgets.CheckboxInput,
        blank=False
    )

    is_control = models.BooleanField()

    products = models.StringField()

    # Demographics
    demogr_age = models.IntegerField(
        label='How old are you?',
        min=18,
        max=100,
    )

    demogr_gender = models.StringField(
        choices=[['Male', 'Male'], ['Female', 'Female'], ['Prefer not to say', 'Prefer not to say']],
        label='What is your gender?',
        widget=widgets.RadioSelect,
    )

    demogr_ai_usage = models.IntegerField(
        label='How often do you use AI tools (e.g. ChatGPT, Gemini, Claude...)?',
        choices=[
            [1, 'Never'], [2, 'Less Than Once per Month'], [3, 'Once per Month'],
            [4, 'Once per Week'], [5, 'Several Times a Week'], [6, 'Daily']
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    demogr_prime = models.BooleanField(
        label='Are you an Amazon Prime member?',
        widget=widgets.RadioSelect,
        choices=[[True, 'Yes'], [False, 'No']],
    )

    IntroductionTime = models.FloatField()
    TaskTime = models.FloatField()
    DemographicsTime = models.FloatField()

class Introduction(Page):
    form_model = 'player'

    from_fields = ['agree_privacypolicy']

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.IntroductionTime = time.time()
        player.is_control = random.choice([True, False])

class Task(Page):
    form_model = 'player'

    from_fields = ['products']

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.TaskTime = time.time()

    @staticmethod
    def live_method(player, data):
        if 'products' in data:
            player.products = json.dumps(data['products'])

class Demographics(Page):
    form_model = 'player'

    form_fields = [
        'demogr_age',
        'demogr_gender',
        'demogr_ai_usage',
        'demogr_prime',
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.DemographicsTime = time.time()

class End(Page):
    pass

page_sequence = [
    Introduction,
    Task,
    Demographics,
    End,
]