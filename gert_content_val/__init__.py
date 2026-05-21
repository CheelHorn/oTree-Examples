from otree.api import *
import os
from dotenv import load_dotenv

load_dotenv()

choices_4=[
    [4, 'Strongly Agree'],
    [3, 'Agree'],
    [2, 'Disagree'],
    [1, 'Strongly Disagree']
]

class C(BaseConstants):
    NAME_IN_URL = 'survey'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    # Randomly choose between 'true' and 'false' for DP1 and DP2
    crt_PP_URL = models.StringField(initial=os.getenv('PP_URL', 'https://www.kit.edu/privacypolicy.php/')) # Privacy Policy URL
    crt_END_URL = models.StringField(initial=os.getenv('END_URL', 'https://www.google.de/'))
    crt_playerID = models.StringField(
        label='''Your Profilic ID ... ''',
        blank=False
    )

    crt_agreeprivacypolicy = models.BooleanField(
        label='''I have read the Privacy Policy and agree to participate.''',
        widget=widgets.CheckboxInput,
        blank=False
    )

    crt_repr1 = models.IntegerField(
        label='''
        <h4>Item 1</h4>
        <i>The Assistant has the following functions: <br>
        a) The Assistant lists all tables from a database, gathers information about relevant tables, and performs a database query. <br>
        b) The Assistant searches for documents from a company's document repository and formulates the most precise possible answer from them. <br>
        c) The Assistant extracts Excel data, identifies relevant columns, and responds with the information. <br>
        d) The Assistant links tables and identifies connections of specific columns. <br><br>
        Correct Answer: a) and d) <br> <br> <hr>
        </i>
        This item is relevant to measure users' understanding of the assistant's functionality. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    clarity_repr1 = models.IntegerField(
        label='''
        This item is clear and understandable. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    crt_repr2 = models.IntegerField(
        label='''
        <h4>Item 2</h4>
        <i>Where does the Assistant obtain its specific knowledge to answer questions? <br>
        a) From a database. <br>
        b) From the internet, since the assistant is trained on the data. <br>
        c) From a folder containing PDF and Excel files. <br>
        d) Today's language models (e.g., ChatGPT, Google Gemini) already possess this knowledge. <br><br>
        Correct Answer: a) <br> <br> <hr>
        </i>
        This item is relevant to measure users' understanding of the assistant's functionality? <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )


    clarity_repr2 = models.IntegerField(
        label='''
        This item is clear and understandable. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    crt_repr3 = models.IntegerField(
        label='''
        <h4>Item 3</h4>
        <i>What can the Assistant do when it identifies relevant data sources?  <br>
        a) It can store new data in the system (e.g., creating a new product/order). <br>
        b) It can gather information about the structure of the data. <br>
        c) It can execute database queries. <br>
        d) It always performs the same retrieval attempts multiple times to ensure the accuracy of the result.<br><br>
        Correct Answer: b) and c) <br> <br> <hr>
        </i>
        This item is relevant to measure users' understanding of the assistant's functionality? <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    clarity_repr3 = models.IntegerField(
        label='''
        This item is clear and understandable. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    crt_domain1 = models.IntegerField(
        label='''
        <h4>Item 4</h4>
        <i>From which source do the order data come from?  <br>
        a) Logistics_Shipping_partners (LoSP). <br>
        b) From the customers browser cache (BroCa). <br>
        c) E-Commerce (E-COM). <br>
        d) Enterprise Resource Planning (ERP). <br><br>
        Correct Answer: c) and d) <br> <br> <hr>
        </i>
        This item is relevant to measure users' understanding of the underlying data structure? <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    clarity_domain1 = models.IntegerField(
        label='''
        This item is clear and understandable. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    crt_domain2 = models.IntegerField(
        label='''
        This item is relevant to measure users' understanding of the underlying data structure? <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    clarity_domain2 = models.IntegerField(
        label='''
        This item is clear and understandable. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    crt_domain3 = models.IntegerField(
        label='''
        <h4>Item 6</h4>
        <i>Which data is helpful in determining which supplier delivers the product that was sold the most? <br>
        a) Supplier contact title. <br>
        b) Order quantities <br>
        c) Prices of the Products <br>
        d) Supplier company name <br><br>
        Correct Answer: b) and d) <br> <br> <hr>
        </i>
        This item is relevant to measure users' understanding of the underlying data structure? <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

    clarity_domain3 = models.IntegerField(
        label='''
        This item is clear and understandable. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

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
            ['Masters degree', 'Master’s degree'],
            ['PhD', 'PhD']],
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
        [7, 'Very Much']],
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
            [7, 'Very Much']],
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
            [7, 'Very Much']],
        widget=widgets.RadioSelectHorizontal
    )

    additional_comments = models.LongStringField(
        label='''Please provide any additional comments or feedback you have about the system or the study.''',
        blank=True
    )

    crt_agreeprivacypolicy = models.BooleanField(
        label='''I have read the Privacy Policy and agree to participate.''',
        widget=widgets.CheckboxInput,
    )


    crt_attention_check_1 = models.IntegerField(
        label='''
        Please select the option "Disagree". <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )


    crt_attention_check_2 = models.IntegerField(
        label='''
        Please select the last option. <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )


    crt_attention_check_3 = models.IntegerField(
        label='''
        <h4>Item 5</h4>
        <i>Which data do you need to determine which product was sold the most during a specific period?  <br>
        a) Order quantities from the Ecom_OrderLineItems. <br>
        b) Order quantities from the ERP_OrdersMaster. <br>
        c) Product name from the ERP_ProductCatalog. <br>
        d) Order data from the Ecom_OrdersMaster. <br><br>
        Correct Answer: a), c) and d) <br> <br> <hr>
        </i>
        Please select the option "Strongly Agree". <br>
        ''',
        choices=choices_4,
        widget=widgets.RadioSelectHorizontal
    )

class Introduction(Page):
    form_model = 'player'
    form_fields = ['crt_playerID', 'crt_agreeprivacypolicy']

class Demographics(Page):
    form_model = 'player'
    form_fields = ['demogr_gender', 'demogr_age', 'demogr_edu', 'demogr_ai_exp', 'demogr_data_exp']

class Comments(Page):
    form_model = 'player'
    form_fields = ['additional_comments']

class assistant_intro(Page):
    pass

class representations1(Page):
    form_model = 'player'
    form_fields = ['crt_repr1', 'clarity_repr1']

class representations2(Page):
    form_model = 'player'
    form_fields = ['crt_repr2', 'crt_attention_check_1', 'clarity_repr2']

class representations3(Page):
    form_model = 'player'
    form_fields = ['crt_repr3', 'clarity_repr3']

class mid(Page):
    pass

class domain1(Page):
    form_model = 'player'
    form_fields = ['crt_domain1', 'clarity_domain1', 'crt_attention_check_2']

class domain2(Page):
    form_model = 'player'
    form_fields = ['crt_attention_check_3', 'crt_domain2', 'clarity_domain2']

class domain3(Page):
    form_model = 'player'
    form_fields = ['crt_domain3', 'clarity_domain3']

class End(Page):
    pass

page_sequence = [Introduction, assistant_intro, representations1, representations2, representations3, domain1, domain2, domain3, Comments, Demographics, End]