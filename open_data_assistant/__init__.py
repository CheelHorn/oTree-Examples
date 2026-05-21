import random, time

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
    NAME_IN_URL = 'texas_open_data'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

    county_list = [
        'ANDERSON','ANDREWS','ANGELINA','ARANSAS','ARCHER','ARMSTRONG','ATASCOSA', 'AUSTIN', 'BAILEY', 'BANDERA', 'BASTROP', 'BAYLOR', 'BEE', 'BELL', 'BEXAR',
        'BLANCO', 'BORDEN', 'BOSQUE', 'BOWIE', 'BRAZORIA', 'BRAZOS', 'BREWSTER', 'BRISCOE', 'BROOKS', 'BROWN', 'BURLESON', 'BURNET', 'CALDWELL', 'CALHOUN', 'CALLAHAN', 
        'CAMERON', 'CAMP', 'CARSON', 'CASS', 'CASTRO', 'CHAMBERS', 'CHEROKEE', 'CHILDRESS', 'CLAY', 'COCHRAN', 'COKE', 'COLEMAN', 'COLLIN', 'COLLINGSWORTH', 'COLORADO',
        'COMAL', 'COMANCHE', 'CONCHO', 'COOKE', 'CORYELL', 'COTTLE', 'CRANE', 'CROCKETT', 'CROSBY', 'CULBERSON', 'DALLAM', 'DALLAS', 'DAWSON', 'DEAF SMITH', 'DELTA',
        'DENTON', 'DEWITT', 'DICKENS', 'DIMMIT', 'DONLEY', 'DUVAL', 'EASTLAND', 'ECTOR', 'EDWARDS', 'EL PASO', 'ELLIS', 'ERATH', 'FALLS', 'FANNIN', 'FAYETTE', 'FISHER',
        'FLOYD', 'FOARD', 'FORT BEND', 'FRANKLIN', 'FREESTONE', 'FRIO', 'GAINES', 'GALVESTON', 'GARZA', 'GILLESPIE', 'GLASSCOCK', 'GOLIAD', 'GONZALES', 'GRAY', 'GRAYSON',
        'GREGG', 'GRIMES', 'GUADALUPE', 'HALE', 'HALL', 'HAMILTON', 'HANSFORD', 'HARDEMAN', 'HARDIN', 'HARRIS', 'HARRISON', 'HARTLEY', 'HASKELL', 'HAYS', 'HEMPHILL',
        'HENDERSON', 'HIDALGO', 'HILL', 'HOCKLEY', 'HOOD', 'HOPKINS', 'HOUSTON', 'HOWARD', 'HUDSPETH', 'HUNT', 'HUTCHINSON', 'IRION', 'JACK', 'JACKSON', 'JASPER', 'JEFF DAVIS',
        'JEFFERSON', 'JIM HOGG', 'JIM WELLS', 'JOHNSON', 'JONES', 'KARNES', 'KAUFMAN', 'KENDALL', 'KENEDY', 'KENT', 'KERR', 'KIMBLE', 'KING', 'KINNEY', 'KLEBERG', 'KNOX',
        'LAMAR', 'LAMB', 'LAMPASAS', 'LASALLE', 'LAVACA', 'LEE', 'LEON', 'LIBERTY', 'LIMESTONE', 'LIPSCOMB', 'LIVE OAK', 'LLANO', 'LOVING', 'LUBBOCK', 'LYNN', 'MADISON',
        'MARION', 'MARTIN', 'MASON', 'MATAGORDA', 'MAVERICK', 'MCCULLOCH', 'MCLENNAN', 'MCMULLEN', 'MEDINA', 'MENARD', 'MIDLAND', 'MILAM', 'MILLS', 'MITCHELL', 'MONTAGUE',
        'MONTGOMERY', 'MOORE', 'MORRIS', 'MOTLEY', 'NACOGDOCHES', 'NAVARRO', 'NEWTON', 'NOLAN', 'NUECES', 'OCHILTREE', 'OLDHAM', 'ORANGE', 'PALO PINTO', 'PANOLA', 'PARKER',
        'PARMER', 'PECOS', 'POLK', 'POTTER', 'PRESIDIO', 'RAINES', 'RANDALL', 'REAGAN', 'REAL', 'RED RIVER', 'REEVES', 'REFUGIO', 'ROBERTS', 'ROBERTSON', 'ROCKWALL', 'RUNNELS',
        'RUSK', 'SABINE', 'SAN AUGUSTINE', 'SAN JACINTO', 'SAN PATRICIO', 'SAN SABA', 'SCHLEICHER', 'SCURRY', 'SHACKELFORD', 'SHELBY', 'SHERMAN', 'SMITH', 'SOMERVELL', 'STARR',
        'STEPHENS', 'STERLING', 'STONEWALL', 'SUTTON', 'SWISHER', 'TARRANT', 'TAYLOR', 'TERRELL', 'TERRY', 'THROCKMORTON', 'TITUS', 'TOM GREEN', 'TRAVIS', 'TRINITY', 'TYLER',
        'UPSHUR', 'UPTON', 'UVALDE', 'VAL VERDE', 'VAN ZANDT', 'VICTORIA', 'WALKER', 'WALLER', 'WARD', 'WASHINGTON', 'WEBB', 'WHARTON', 'WHEELER', 'WICHITA', 'WILBARGER',
        'WILLACY', 'WILLIAMSON', 'WILSON', 'WINKLER', 'WISE', 'WOOD', 'YOAKUM', 'YOUNG', 'ZAPATA', 'ZAVALA'
    ]

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):

    survey_id = models.StringField(
        label='''Please enter your Connect ID''',
        blank=False
    )

    agree_privacypolicy = models.BooleanField(
        label='''I have read the Privacy Policy and agree to participate.''',
        widget=widgets.CheckboxInput,
        blank=False
    )

    DP1_isActive = models.StringField()
    DP2_isActive = models.StringField()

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

    demogr_edu = models.StringField(
        label='What is your highest level of education?',
        choices=[
            ['No education', 'No education'],
            ['Primary education', 'Primary education'],
            ['Secondary education', 'Secondary education'],
            ['Undergraduate', 'Undergraduate'],
            ['Master’s degree', 'Master’s degree'],
            ['PhD', 'PhD'],
        ],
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

    demogr_analysis_usage = models.IntegerField(
        label='How often do you use data analysis tools (e.g. Microsoft Excel, Microsoft PowerBI, Tableau...)?',
        choices=[
            [1, 'Never'], [2, 'Less Than Once per Month'], [3, 'Once per Month'],
            [4, 'Once per Week'], [5, 'Several Times a Week'], [6, 'Daily']
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    demogr_sql_knowledge = models.IntegerField(
        label='How would you rate your knowledge of SQL (a language for interacting with databases)?',
        choices=[
            [1, 'No Knowledge'], [2, 'Very Limited'], [3, 'Limited'],
            [4, 'Moderate'], [5, 'Good'], [6, 'Very Good'], [7, 'Expert'],
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    task_1_agency = models.StringField(
        label='Which agency used the most funds in 2024?',
    )
    task_1_amount = models.StringField(
        label='How much money did that agency spend in 2024?',
    )
    task_1_certainty = models.IntegerField(
        label='How certain are you about your answers to the questions of the previous task?',

        choices=[
            [1, 'Not at all certain'],
            [2, 'Slightly certain'],
            [3, 'Somewhat certain'],
            [4, 'Very certain'],
            [5, 'Extremely certain'],
        ],
        widget=widgets.RadioSelect,
    )

    task_2_county = models.StringField()
    task_2_category1 = models.StringField(
        label='Which is the top spending category in that county?',
    )
    task_2_category2 = models.StringField(
        label='Which is the second highest spending category in that county?',
    )
    task_2_category3 = models.StringField(
        label='Which is the third highest spending category in that county?',
    )
    task_2_certainty = models.IntegerField(
        label='How certain are you about your answers to the questions of the previous task?',

        choices=[
            [1, 'Not at all certain'],
            [2, 'Slightly certain'],
            [3, 'Somewhat certain'],
            [4, 'Very certain'],
            [5, 'Extremely certain'],
        ],
        widget=widgets.RadioSelect,
    )

    task_3_spending_2024 = models.StringField(
        label='How much did the Senate spend on travel in 2024?',
    )
    task_3_spending_2023 = models.StringField(
        label='How much did the Senate spend on travel in 2023?',
    )
    task_3_certainty = models.IntegerField(
        label='How certain are you about your answers to the questions of the previous task?',

        choices=[
            [1, 'Not at all certain'],
            [2, 'Slightly certain'],
            [3, 'Somewhat certain'],
            [4, 'Very certain'],
            [5, 'Extremely certain'],
        ],
        widget=widgets.RadioSelect,
    )

# ---- Manipulation Checks ----
# The open data assistant...
    mc_DP1 = models.IntegerField(
        label="... displayed a list of identified datasets on the right and allowed me to explore them on my own.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )
    mc_DP2 = models.IntegerField(
        label="... provided an explanation in the chat describing how it arrived at its responses. ",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

# ---- Transparent Interaction ----
# When using the Open Data assistant ...

    teu_ti1 = models.IntegerField(
        label="... I find it easy to get to the information I need through the system's interface.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ti2 = models.IntegerField(
        label="... I find it easy to use its natural language interface to access the information I need.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ti3 = models.IntegerField(
        label="... I am not troubled by the interface in obtaining content I need.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ti4 = models.IntegerField(
        label="... I find that the system's interface provides me with a user-friendly way to get the information I need.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ti5 = models.IntegerField(
        label="... I have no difficulty interacting with the system to get the information I need.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )
    

# ---- Representational Fidelity ----
# When using the Open Data assistant ...

    teu_rf1 = models.IntegerField(
        label="... I find the information it provides me is sufficiently complete.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_rf2 = models.IntegerField(
        label="... I find the information it provides me is sufficiently clear.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )
    
    teu_rf3 = models.IntegerField(
        label="... I find the information it provides me is sufficiently correct.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )
    
    teu_rf4 = models.IntegerField(
        label="... I find the information it provides me is sufficiently meaningful.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )


# ---- Informed Action ----
# When I obtain information from the Open Data Assistant ...

    teu_ia1 = models.IntegerField(
        label="... I look for key parts of it that I can act upon to improve my task performance.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ia2 = models.IntegerField(
        label="... I leverage good pieces of it to improve my knowledge about the Texas government.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ia3 = models.IntegerField(
        label="... I avoid acting upon information that I think is suspect.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    teu_ia4 = models.IntegerField(
        label="... I act upon reliable numbers in the output to make better decisions.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

# --- Government Transparency ----
# With the Open Data Assistant and its underlying data ...
    gov_gt1 = models.IntegerField(
        label="... the Texas government makes its actions transparent.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    gov_gt2 = models.IntegerField(
        label="... the Texas government allows the public to hold it accountable.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    gov_gt3 = models.IntegerField(
        label="... the public can understand what the Texas government is doing.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    gov_gt4 = models.IntegerField(
        label="... the Texas government shows that it has nothing to hide.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

# ---- Trust in gov
# I think ...
    gov_tg1 = models.IntegerField(
        label="... I can trust the Texas government.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    gov_tg2 = models.IntegerField(
        label="... the Texas government acts in the best interest of its citizens.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    gov_tg3 = models.IntegerField(
        label="... the Texas government is trustworthy.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    societal_impact_comment = models.LongStringField(
        label='In your opinion, to what extent can the Open Data Assistant help make the Texas government more transparent and accountable? (mandatory)',
    )

    feedback_comments= models.LongStringField(
        label='Do you have any additional feedback or comments about the Open Data Assistant? (optional)',
        blank=True
    )

    technical_issues_comment = models.LongStringField(
        label='Did you experience any technical issues while using the Open Data Assistant? If yes, please describe them. (optional)',
        blank=True
    )

    ac_ia = models.IntegerField(
        label="... please select 'Somewhat Agree' for this question.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )

    ac_gt = models.IntegerField(
        label="... please select 'Disagree' for this question.",
        choices=choices_7,
        widget=widgets.RadioSelectHorizontal,
    )
    # Timestamps
    IntroductionTime = models.FloatField()
    DemographicsTime = models.FloatField()
    TutorialTime = models.FloatField()
    Task1_IntroTime = models.FloatField()
    Task1Time = models.FloatField()
    Task1_CertaintyTime = models.FloatField()
    Task2_IntroTime = models.FloatField()
    Task2Time = models.FloatField()
    Task2_CertaintyTime = models.FloatField()
    Task3_IntroTime = models.FloatField()
    Task3Time = models.FloatField()
    Task3_CertaintyTime = models.FloatField()
    TransitionTime = models.FloatField()
    ManipulationCheckTime = models.FloatField()
    EffectiveUseTime = models.FloatField()
    SocietalImpactTime = models.FloatField()
    CommentsTime = models.FloatField()

class Introduction(Page):
    form_model = 'player'
    form_fields = [
        'survey_id',
        'agree_privacypolicy'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.DP1_isActive = 'true'
        player.DP2_isActive = 'true' #random.choice(['true', 'false'])
        player.IntroductionTime = time.time()


class Demographics(Page):
    form_model = 'player'
    form_fields = [
        'demogr_age',
        'demogr_gender',
        'demogr_edu',
        'demogr_ai_usage',
        'demogr_analysis_usage',
        'demogr_sql_knowledge'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.DemographicsTime = time.time()

class Tutorial(Page):
    form_model = 'player'

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.TutorialTime = time.time()

class Task1_Intro(Page):
    
    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task1_IntroTime = time.time()

class Task1(Page):
    form_model = 'player'
    form_fields = [
        'task_1_agency',
        'task_1_amount',
        ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task1Time = time.time()

class Task1_Certainty(Page):
    form_model = 'player'
    form_fields = [
        'task_1_certainty'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task1_CertaintyTime = time.time()

class Task2_Intro(Page):
    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task2_IntroTime = time.time()

class Task2(Page):
    form_model = 'player'
    form_fields = [
        'task_2_county',
        'task_2_category1',
        'task_2_category2',
        'task_2_category3',
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task2Time = time.time()

class Task2_Certainty(Page):
    form_model = 'player'
    form_fields = [
        'task_2_certainty'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task2_CertaintyTime = time.time()

class Task3_Intro(Page):
    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task3_IntroTime = time.time()

class Task3(Page):
    form_model = 'player'
    form_fields = [
        'task_3_spending_2024',
        'task_3_spending_2023'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task3Time = time.time()

class Task3_Certainty(Page):
    form_model = 'player'
    form_fields = [
        'task_3_certainty'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.Task3_CertaintyTime = time.time()

class Transition(Page):
    @staticmethod
    def before_next_page(player, timeout_happened):
        player.TransitionTime = time.time()

class ManipulationCheck(Page):
    form_model = 'player'
    form_fields = [
        'mc_DP1',
        'mc_DP2',
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.ManipulationCheckTime = time.time()

class EffectiveUse(Page):
    form_model = 'player'
    form_fields = [
        'teu_ti1',
        'teu_ti2',
        'teu_ti3',
        'teu_ti4',
        'teu_ti5',
        'teu_rf1',
        'teu_rf2',
        'teu_rf3',
        'teu_rf4',
        'teu_ia1',
        'ac_ia',
        'teu_ia2',
        'teu_ia3',
        'teu_ia4',
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.EffectiveUseTime = time.time()

class SocietalImpact(Page):
    form_model = 'player'
    form_fields = [
        'gov_gt1',
        'gov_gt2',
        'ac_gt',
        'gov_gt3',
        'gov_gt4',
        'gov_tg1',
        'gov_tg2',
        'gov_tg3',
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.SocietalImpactTime = time.time()


class Comments(Page):
    form_model = 'player'
    form_fields = [
        'societal_impact_comment',
        'feedback_comments',
        'technical_issues_comment'
    ]

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.CommentsTime = time.time()

class End(Page):
    pass

page_sequence = [Introduction, Tutorial, Demographics, Task1_Intro, Task1, Task1_Certainty, Task2_Intro, Task2, Task2_Certainty, Task3_Intro, Task3, Task3_Certainty, Transition, ManipulationCheck, EffectiveUse, SocietalImpact, Comments, End]