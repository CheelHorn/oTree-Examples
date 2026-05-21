from os import environ

# Set OTREE_PRODUCTION for production mode
#OTREE_PRODUCTION = environ.get('OTREE_PRODUCTION', 'True') == 'True'  # Default to True if not set

# Set Debug to False for production mode
#DEBUG = False

DATABASE_URL=environ.get('DATABASE_URL')

SESSION_CONFIGS = [
    dict(
        name='open_data_assistant', app_sequence=['open_data_assistant'], num_demo_participants=30
    ),
    dict(
        name='sql_explanations', app_sequence=['sql_explanations'], num_demo_participants=30
    ),
    dict(
        name='shopping_assistant', app_sequence=['shopping_assistant'], num_demo_participants=30
    ),
    dict(
        name='gao_survey', app_sequence=['gao_survey'], num_demo_participants=30
    )
]

# if you set a property in SESSION_CONFIG_DEFAULTS, it will be inherited by all configs
# in SESSION_CONFIGS, except those that explicitly override it.
# the session config can be accessed from methods in your apps as self.session.config,
# e.g. self.session.config['participation_fee']

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00, participation_fee=0.00, doc=""
)

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

# ISO-639 code
# for example: de, fr, ja, ko, zh-hans
LANGUAGE_CODE = 'en'

# e.g. EUR, GBP, CNY, JPY
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True

ROOMS = [
]

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')

DEMO_PAGE_INTRO_HTML = """
Here are some oTree games.
"""


SECRET_KEY = '4952073625836'

INSTALLED_APPS = ['otree']
