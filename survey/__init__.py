from otree.api import *
import os
import random

from dotenv import load_dotenv
load_dotenv()

choices_7=[
            [1, 'Strongly Disagree'],
            [2, 'Disagree'],
            [3, 'Somewhat Disagree'],
            [4, 'Neutral'],
            [5, 'Somewhat Agree'],
            [6, 'Agree'],
            [7, 'Strongly Agree'],
        ]


class C(BaseConstants):
    NAME_IN_URL = 'contetn_validity'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # Randomly choose between 'true' and 'false' for DP1 and DP2
    crt_DP1 = models.StringField()
    crt_DP2 = models.StringField()
    crt_DA_URL = models.StringField(initial=os.getenv('DA_URL', 'https://datif-pz-dist-sbx-app-01.azurewebsites.net/'))
    crt_PP_URL = models.StringField(initial=os.getenv('PP_URL', 'https://www.kit.edu/privacypolicy.php/'))
    crt_END_URL = models.StringField(initial=os.getenv('END_URL', 'https://www.google.de/'))
        
    crt_playerID = models.StringField(
        label='''
        Your Profilic ID ... ''',
        blank=False
    )

    crt_agreeprivacypolicy = models.BooleanField(
        label='''I have read the Privacy Policy and agree to participate.''',
        widget=widgets.CheckboxInput,
        blank=False
    )

    ctr_task1 = models.StringField(blank=False)
    ctr_task2 = models.StringField(blank=False)
    ctr_task3 = models.StringField(blank=False)

    crt_sub1 = models.IntegerField(
    label='''
        While using the system, I noticed that its user interface provides me with a user-friendly way to obtain data/information.
        ''',
    choices=choices_7,
    widget=widgets.RadioSelectHorizontal
    )
    crt_sub2 = models.IntegerField(
    label='''
    I found it easy to understand how the assistant processes information to provide me an answer.
    ''',
    choices=choices_7,
    widget=widgets.RadioSelectHorizontal
    )

    crt_sub3 = models.IntegerField(
        label='''
        I had to put in a lot of effort to refine my question so that the assistant could provide a helpful answer.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub4 = models.IntegerField(
        label='''
        I had to put in a lot of effort to understand whether the assistants answer was relevant and correct for the specific problem.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub5 = models.IntegerField(
        label='''
        I found it easy to understand which specific information (tables, columns, etc.) was available in the database.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub6 = models.IntegerField(
        label='''
        I am confident that I understood for which questions the data assistant is useful.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub7 = models.IntegerField(
        label='''
        Through interaction with the assistant, I receive all the necessary information to fully understand and utilize the data and its structure.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub8 = models.IntegerField(
        label='''
        The assistants approach and responses are unclear and difficult to understand.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub9 = models.IntegerField(
        label='''
        The information provided by the assistant is accurate and correct.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )

    crt_sub10 = models.IntegerField(
        label='''
        When I use the assistant system, I find the information it provides relevant to my question/problem.
        ''',
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal
    )
    ctr_obj = models.StringField()
    ctr_obj2 = models.StringField()
    ctr_obj3 = models.StringField()
    ctr_obj4 = models.StringField()
    ctr_obj5 = models.StringField()
    ctr_obj6 = models.StringField()

    demogr_gender = models.StringField(
        choices=[['Male', 'Male'], ['Female', 'Female'], ['Prefer not to say', 'Prefer not to say']],
        label='What is your gender?',
        widget=widgets.RadioSelect,
    )
    demogr_age = models.IntegerField(label='How old are you ?', min=18, max=100)

    # Education level field with RadioSelect widget
    demogr_edu = models.StringField(
        choices=[
            ['No education', 'No education'],
            ['Primary education', 'Primary education'],
            ['Secondary education', 'Secondary education'],
            ['Undergraduate', 'Undergraduate'],
            ['Master’s degree', 'Master’s degree'],
            ['PhD', 'PhD']
        ],
        label='What is your highest level of education?',
        widget=widgets.RadioSelect,
    )
    demogr_data_exp = models.IntegerField(
        label='''
        How much experience do you have with data analysis programs (e.g., Excel, PowerBI, Tableau)? 7-point Likert scale (very little to very much)
        ''',
        choices=[
        [1, 'Very Little'],
        [2, 'Little'],
        [3, 'Somewhat Little'],
        [4, 'Moderate'],
        [5, 'Somewhat Much'],
        [6, 'Much'],
        [7, 'Very Much'],
    ],
        widget=widgets.RadioSelectHorizontal
    )
    demogr_ai_exp = models.IntegerField(
        label='''
        How often do you use AI assistants (e.g., ChatGPT)?  7-point Likert scale (very little to very much)
        ''',
        choices=[
        [1, 'Very Little'],
        [2, 'Little'],
        [3, 'Somewhat Little'],
        [4, 'Moderate'],
        [5, 'Somewhat Much'],
        [6, 'Much'],
        [7, 'Very Much'],
    ],
        widget=widgets.RadioSelectHorizontal
    )

    demogr_data_exp = models.IntegerField(
        label='''
        How much experience do you have with data analysis programs (e.g., Excel, PowerBI, Tableau)? 7-point Likert scale (very little to very much)
        ''',
        choices=[
        [1, 'Very Little'],
        [2, 'Little'],
        [3, 'Somewhat Little'],
        [4, 'Moderate'],
        [5, 'Somewhat Much'],
        [6, 'Much'],
        [7, 'Very Much'],
    ],
        widget=widgets.RadioSelectHorizontal
    )

    additional_comments = models.LongStringField(
        label='''Please provide any additional comments or feedback you have about the system or the study.''',
        blank=True)

    crt_agreeprivacypolicy = models.BooleanField(
        label='''I have read the Privacy Policy and agree to participate.''',
        widget=widgets.CheckboxInput,
    )



# FUNCTIONS

# PAGES
class Introduction(Page):
    form_model = 'player'
    form_fields = [
        'crt_playerID',
        'crt_agreeprivacypolicy'
    ]
    @staticmethod
    def before_next_page(player, timeout_happened):
        player.crt_DP1 = random.choice(['true', 'false'])
        player.crt_DP2 = random.choice(['true', 'false'])

class UseAssistantDemo(Page):
    form_model='player'

class UseAssistant(Page):
    form_model='player'
    form_fields = ['ctr_task1']

class UseAssistant2(Page):
    form_model='player'
    form_fields = ['ctr_task2']

class UseAssistant3(Page):
    form_model='player'
    form_fields = ['ctr_task3']

class QuestionaireSubjective(Page):
    form_model='player'
    form_fields = [
    'crt_sub1',
    'crt_sub2',
    'crt_sub3',
    'crt_sub4',
    'crt_sub5',
    'crt_sub6'
    ]

class QuestionaireSubjective2(Page):
    form_model='player'
    form_fields = [
    'crt_sub7',
    'crt_sub8',
    'crt_sub9',
    'crt_sub10'
    ]

class QuestionaireComp(Page):
    form_model='player'
    form_fields = ['ctr_obj', 'ctr_obj2', 'ctr_obj3', 'ctr_obj4', 'ctr_obj5', 'ctr_obj6']


class Demographics(Page):
    form_model = 'player'
    form_fields = ['demogr_gender', 'demogr_age', 'demogr_edu', 'demogr_ai_exp', 'demogr_data_exp']

class Comments(Page):
    form_model = 'player'
    form_fields = ['additional_comments']

class End(Page):
    pass




page_sequence = [Introduction, UseAssistantDemo, UseAssistant, UseAssistant2, UseAssistant3, QuestionaireSubjective, QuestionaireSubjective2, QuestionaireComp, Demographics, Comments, End]
