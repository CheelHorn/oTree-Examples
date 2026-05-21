# tasks/__init__.py
import os
import random
from otree.api import *


class C(BaseConstants):
    NAME_IN_URL = 'tasks'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    PROTOTYPE_URL = "https://751b0286-c87b-4978-94ec-2e9a5578c356.ka.bw-cloud-instance.org/app/"
    PP_URL = "https://www.kit.edu/privacypolicy.php/"
    END_URL = "https://app.prolific.com/submissions/complete?cc=CYEM6KKC"


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


def creating_session(subsession: Subsession):
    players = subsession.get_players()
    n = len(players)
    labels = [True] * (n // 2) + [False] * (n - n // 2)
    random.shuffle(labels)
    for p, is_treatment in zip(players, labels):
        p.participant.vars['EXPL_MODE'] = is_treatment
        p.expl_mode = is_treatment  


class Player(BasePlayer):
    user_id = models.StringField(
        label='Your Prolific ID …',
        blank=False,
    )
    agree = models.BooleanField(
        label='I have read the Privacy Policy and agree to participate.',
        widget=widgets.CheckboxInput,
    )

    expl_mode = models.BooleanField() 

    # --- SQL Pretest (Single Choice) ---
    pretest_select = models.StringField(
        label='What does SELECT do?',
        choices=[
            ['A', 'Defines which columns appear in the result table.'],           # correct
            ['B', 'Selects which tables are referenced by the query.'],           # wrong
            ['C', 'Chooses which rows are kept in the result set.'],              # wrong
            ['D', 'I dont know'],
        ],
        widget=widgets.RadioSelect,
    )

    pretest_join = models.StringField(
        label='What does JOIN do?',
        choices=[
            ['A', 'Joins two columns of a table into one for addition/ subtraction.'],      # wrong
            ['B', 'Combines rows from two tables based on a matching condition.'],          # correct
            ['C', 'Adds a defined row into a given data table.'],                           # wrong
            ['D', 'I dont know'],
        ],
        widget=widgets.RadioSelect,
    )

    pretest_where = models.StringField(
        label='What does WHERE do?',
        choices=[
            ['A', 'Filters rows based on a condition before any grouping/aggregation.'],               # correct
            ['B', 'Defines the location/ tables from which the data is pulled.'],                      # wrong
            ['C', 'Combines rows from different tables where the defined condition is true.'],         # wrong
            ['D', 'I dont know'],
        ],
        widget=widgets.RadioSelect,
    )

    pretest_group_by = models.StringField(
        label='What does GROUP BY do?',
        choices=[
            ['A', 'Groups columns into one table by the defined condition.'],                            # wrong
            ['B', 'Filters groups after aggregation using conditions.'],                                 # wrong
            ['C', 'Groups rows that share the same values so you can aggregate per group.'],             # correct
            ['D', 'I dont know'],
        ],
        widget=widgets.RadioSelect,
    )

    pretest_having = models.StringField(
        label='What does HAVING do?',
        choices=[
            ['A', 'Potentially removes rows after group operation.'],                     # correct
            ['B', 'Divides rows into groups having the defined condition.'],              # wrong
            ['C', 'Picks which columns are returned by the query.'],                      # wrong
            ['D', 'I dont know'],
        ],
        widget=widgets.RadioSelect,
    )

    # -------------------------
    # Task 1
    # -------------------------
    task_1_mc_a = models.BooleanField(
        label='It filters out all orders with order_id below 900.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_1_mc_b = models.BooleanField(
        label='Returns order_id and freight for orders whose freight is greater than 900.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_1_mc_c = models.BooleanField(
        label='WHERE filters out all rows of the orders table whose freight column is at least 900.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_1_mc_d = models.BooleanField(
        label='The query returns only orders where the freight column is at least 900.',
        widget=widgets.CheckboxInput, blank=True,
    )

    # -------------------------
    # Task 2
    # -------------------------
    task_2_mc_a = models.BooleanField(
        label='Sorts the table categories by its category column.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_2_mc_b = models.BooleanField(
        label='The query returns the category_name and category_id for all categories, sorted in descending order by their category_id.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_2_mc_c = models.BooleanField(
        label='The query orders the categories table with lowest category_id first.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_2_mc_d = models.BooleanField(
        label='The query sorts all categories by their category_id in decreasing order.',
        widget=widgets.CheckboxInput, blank=True,
    )

    # -------------------------
    # Task 3
    # -------------------------
    task_3_1_mc_a = models.BooleanField(
        label='Merges the table city c with the table employees e.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_3_1_mc_b = models.BooleanField(
        label='Customers who live in a city where no employee lives are excluded from the intermediate join result.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_3_1_mc_c = models.BooleanField(
        label='The INNER JOIN matches the city column of customers with the city column of employees.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_3_1_mc_d = models.BooleanField(
        label='All customers and employees appear in the intermediate join result set.',
        widget=widgets.CheckboxInput, blank=True,
    )

    task_3_2_mc_a = models.BooleanField(
        label='It produces one result row per city, i.e. duplicate cities collapse.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_3_2_mc_b = models.BooleanField(
        label='It groups all cities into one group.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_3_2_mc_c = models.BooleanField(
        label='The operation groups rows in the city table.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_3_2_mc_d = models.BooleanField(
        label='It groups customers who share the same city into one group.',
        widget=widgets.CheckboxInput, blank=True,
    )

    # -------------------------
    # Task 4
    # -------------------------
    task_4_1_mc_a = models.BooleanField(
        label='The HAVING clause filters out all groups whose category_id is over 4.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_4_1_mc_b = models.BooleanField(
        label='It keeps only groups where the category_id is higher than 4.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_4_1_mc_c = models.BooleanField(
        label='The HAVING clause keeps only groups who have more than 4 avg_units_in_stock.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_4_1_mc_d = models.BooleanField(
        label='It returns all products whose category_id is at least 4.',
        widget=widgets.CheckboxInput, blank=True,
    )

    task_4_2_mc_a = models.BooleanField(
        label='The query first computes the avg_units_in_stock of all products and then groups the products by their category_id.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_4_2_mc_b = models.BooleanField(
        label='The query fetches the avg_units_in_stock column from the units_in_stock table.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_4_2_mc_c = models.BooleanField(
        label='The query calculates the average of the column units_in_stock for each product category.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_4_2_mc_d = models.BooleanField(
        label='AVG(p.units_in_stock) is computed based on the grouped products.',
        widget=widgets.CheckboxInput, blank=True,
    )

    # -------------------------
    # Task 5
    # -------------------------
    task_5_mc_a = models.BooleanField(
        label='The JOINs combine the employees, orders, and customers table.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_5_mc_b = models.BooleanField(
        label='The intermediate result of the JOINs includes only customers who have placed at least one order.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_5_mc_c = models.BooleanField(
        label='The intermediate result of the JOINs includes all customers.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_5_mc_d = models.BooleanField(
        label='customers is first combined with employees based on the employee_id and then the orders table is added to them based on the customer_id.',
        widget=widgets.CheckboxInput, blank=True,
    )

    # -------------------------
    # Task 6
    # -------------------------
    task_6_1_mc_a = models.BooleanField(
        label='First the expensive_orders table is fetched and limited to orders where the freight is more than 800.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_6_1_mc_b = models.BooleanField(
        label='After the FULL JOIN, the second inner SELECT statement is resolved.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_6_1_mc_c = models.BooleanField(
        label='The second SELECT statement returns the customer_id and city of all customers living in Sao Paulo and assigns the alias c to this intermediate result table.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_6_1_mc_d = models.BooleanField(
        label='In total, the inner SELECT statements return two columns, the customer_id and the freight column.',
        widget=widgets.CheckboxInput, blank=True,
    )

    task_6_2_mc_a = models.BooleanField(
        label='The query FULL JOINs the expensive_orders table with the customers table.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_6_2_mc_b = models.BooleanField(
        label='Orders from expensive_orders which have not been ordered by a customer from Sao Paulo will receive a None value for the customer_id.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_6_2_mc_c = models.BooleanField(
        label='The final result includes all customers whose city value is Sao Paulo.',
        widget=widgets.CheckboxInput, blank=True,
    )
    task_6_2_mc_d = models.BooleanField(
        label='The result includes only customers from São Paulo who have placed an order with a freight of more than 800.',
        widget=widgets.CheckboxInput, blank=True,
    )

    # -------------------------
    # Demographics
    # -------------------------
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
    demogr_field_of_study = models.StringField(
        label="What is your field of study?",
        choices=[
            ['Computer Science', 'Computer Science'],
            ['Mathmatics', 'Mathmatics'],
            ['Engineering', 'Engineering'],
            ['Business/Economics', 'Business/Economics'],
            ['Natural Sciencens', 'Natural Sciencens'],
            ['Social Sciences', 'Social Sciences'],
            ['Other', 'Other'],
        ],
        widget=widgets.RadioSelect,
    )

    demogr_sql_knowledge = models.IntegerField(
        label='How would you rate your SQL knowledge?',
        choices=[
            [1, 'No Knowledge'], [2, 'Very Limited'], [3, 'Limited'],
            [4, 'Moderate'], [5, 'Good'], [6, 'Very Good'], [7, 'Expert'],
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    demogr_sql_exp = models.IntegerField(
        label='How many years of experience do you have in SQL?',
        choices=[
            [1, '0'], [2, '< 1'], [3, '1-2'],
            [4, '3-5'], [5, '6-10'], [6, '>10']
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    demogr_programming_exp = models.IntegerField(
        label='How many years of general experience in programming do you have?',
        choices=[
            [1, '0'], [2, '< 1'], [3, '1-2'],
            [4, '3-5'], [5, '6-10'], [6, '>10']
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    demogr_ai_usage = models.IntegerField(
        label='How often do you use AI tools (e.g. ChatGPT)?',
        choices=[
            [1, 'Never'], [2, 'Daily'], [3, 'Several Times a Week'],
            [4, 'Once per Week'], [5, 'Once per Month'], [6, 'Less Frequently'],
        ],
        widget=widgets.RadioSelectHorizontal,
    )
    

    # -------------------------
    # Comments
    # -------------------------
    additional_comments = models.LongStringField(
        label='Please provide any additional comments or feedback you have about the system or the study.',
        blank=True
    )


class PrototypeMixin:
    @staticmethod
    def vars_for_template(player: Player):
        return dict(PROTOTYPE_URL=C.PROTOTYPE_URL)


class Introduction(Page):
    form_model = 'player'
    form_fields = ['user_id', 'agree']

    @staticmethod
    def error_message(player: Player, values):
        errors = {}
        if not values.get('user_id'):
            errors['user_id'] = 'Please enter your Prolific ID.'
        if not values.get('agree'):
            errors['agree'] = 'You must agree to participate to continue.'
        return errors or None

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.participant.vars['UID'] = player.user_id
        player.participant.label = player.user_id


class Demographics(Page):
    form_model = 'player'
    form_fields = [
        'demogr_age',
        'demogr_gender',
        'demogr_edu',
        'demogr_field_of_study',
        'demogr_sql_knowledge',
        'demogr_sql_exp',
        'demogr_programming_exp',
        'demogr_ai_usage',
    ]


class SQLTest(Page):
    form_model = 'player'
    form_fields = [
        'pretest_select',
        'pretest_join',
        'pretest_where',
        'pretest_group_by',
        'pretest_having',
    ]


class Task_1(PrototypeMixin, Page):
    form_model = 'player'
    form_fields = ['task_1_mc_a', 'task_1_mc_b', 'task_1_mc_c', 'task_1_mc_d']


class Task_2(PrototypeMixin, Page):
    form_model = 'player'
    form_fields = ['task_2_mc_a', 'task_2_mc_b', 'task_2_mc_c', 'task_2_mc_d']


class Task_3(PrototypeMixin, Page):
    form_model = 'player'
    form_fields = [
        'task_3_1_mc_a', 'task_3_1_mc_b', 'task_3_1_mc_c', 'task_3_1_mc_d',
        'task_3_2_mc_a', 'task_3_2_mc_b', 'task_3_2_mc_c', 'task_3_2_mc_d',
    ]


class Task_4(PrototypeMixin, Page):
    form_model = 'player'
    form_fields = [
        'task_4_1_mc_a', 'task_4_1_mc_b', 'task_4_1_mc_c', 'task_4_1_mc_d',
        'task_4_2_mc_a', 'task_4_2_mc_b', 'task_4_2_mc_c', 'task_4_2_mc_d',
    ]


class Task_5(PrototypeMixin, Page):
    form_model = 'player'
    form_fields = ['task_5_mc_a', 'task_5_mc_b', 'task_5_mc_c', 'task_5_mc_d']


class Task_6(PrototypeMixin, Page):
    form_model = 'player'
    form_fields = [
        'task_6_1_mc_a', 'task_6_1_mc_b', 'task_6_1_mc_c', 'task_6_1_mc_d',
        'task_6_2_mc_a', 'task_6_2_mc_b', 'task_6_2_mc_c', 'task_6_2_mc_d',
    ]


class Comments(Page):
    form_model = 'player'
    form_fields = ['additional_comments']

class End(Page):
    pass


page_sequence = [
    Introduction,
    Demographics,
    SQLTest,
    Task_1, Task_2, Task_3, Task_4, Task_5, Task_6,
    Comments, 
    End,
]
