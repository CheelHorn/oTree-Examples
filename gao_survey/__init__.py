from otree.api import *

automation_choices = [
    [1, 'Fully Manual'],
    [2, 'Mostly Manual'],
    [3, 'Partially Automated'],
    [4, 'Mostly Automated'],
    [5, 'Fully Automated'],
]

frequency_choices_1 = [
    [1, 'Never'],
    [2, 'Rarely'],
    [3, 'A few times per month'],
    [4, 'A few times per week'],
    [5, 'Once a day'],
    [6, 'Several times a day'],
]

frequency_choices_2 = [
    [1, 'Never'],
    [2, 'Rarely'],
    [3, 'Sometimes'],
    [4, 'Often'],
    [5, 'Always'],
]

agree_choices = [
    [1, 'Strongly Disagree'],
    [2, 'Disagree'],
    [3, 'Neutral'],
    [4, 'Agree'],
    [5, 'Strongly Agree'],
]

percentage_choices = [
    [1, '80-100%'],
    [2, '60-80%'],
    [3, '40-60%'],
    [4, '20-40%'],
    [5, '0-20%'],
]

autonomy_choices = [
    [1, 'No autonomy'],
    [2, 'Low autonomy'],
    [3, 'Moderate autonomy'],
    [4, 'High autonomy'],
    [5, 'Very high autonomy'],
]

interaction_style_choices = [
    'I use it mainly for one-off prompts',
    'I use it for iterative back-and-forth collaboration',
    'I use it to generate drafts that I refine manually',
    'I use it as part of a structured workflow with several steps',
    'I use it with connected tools or automations',
    'Other',
]

class C(BaseConstants):
    NAME_IN_URL = 'genai_automation_survey'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

    TOOL_CHOICES = [
        'ChatGPT',
        'Claude',
        'Gemini',
        'Microsoft Copilot',
        'Perplexity',
        'NotebookLM',
        'Midjourney',
        'GitHub Copilot',
        'Cursor / Windsurf / AI coding IDE',
        'n8n / Make / Zapier / workflow automation tools',
        'Autonomous agent tools (e.g. OpenClaw or similar)',
        'Multi-agent systems / agent orchestration frameworks',
        'Other',
        'I currently do not use such tools'
    ]

class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass

class Player(BasePlayer):

    automation_scheduling = models.IntegerField(
        choices=automation_choices,
        label='Scheduling meetings'
    )

    automation_emails = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Managing emails'
    )

    automation_search = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Searching for information'
    )

    automation_summarizing = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Summarizing content'
    )

    automation_proofreading = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Document proofreading or revision'
    )

    automation_content = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Content creation (e.g., writing reports, creating presentations)'
    )

    automation_data = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Data entry or formatting'
    )

    automation_coding = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Coding or software development'
    )

    automation_tasks = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Task planning and prioritization'
    )

    automation_learning = models.IntegerField(
        choices=automation_choices,
        widget=widgets.RadioSelect,
        label='Learning (e.g., exam preparation)'
    )

    tasks_for_automation = models.LongStringField(
        label='Are there tasks you perform that you believe could benefit from increased automation? Please specify.'
    )

    tasks_not_for_automation = models.LongStringField(
        label='Are there tasks you perform that you believe should not be automated? Why?'
    )

    genai_usage_frequency = models.IntegerField(
        choices=frequency_choices_1,
        widget=widgets.RadioSelect,
        label='How frequently do you use GenAI tools for personal, academic, or work-related tasks?'
    )

    genai_usage_tools = models.StringField(
        blank=True
    )

    genai_usage_others = models.StringField(
        label="Please specify the other tool:", 
        blank=True
    )

    genai_writing_assistance = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Writing assistance'
    )

    genai_brainstorming_ideation = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Brainstorming and ideation'
    )

    genai_summarizing_articles = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Summarizing articles or papers'
    )

    genai_coding_programming = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Coding or programming help'
    )

    genai_translation_language = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Translation or language support'
    )

    genai_creating_visuals = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Creating images or visual material'
    )

    genai_research_search = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Research and information search'
    )

    genai_planning_projects = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Planning tasks or projects'
    )

    genai_learning_exam_prep = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Learning or exam preparation'
    )

    genai_automating_tasks = models.IntegerField(
        choices=percentage_choices,
        widget=widgets.RadioSelect,
        label='Automating recurring digital tasks'
    )

    interaction_style = models.StringField(
        choices=interaction_style_choices,
        widget=widgets.RadioSelect,
        label='When using GenAI, what is your most common interaction style?'
    )

    interaction_style_other = models.StringField(
        label='Please specify the other interaction style:',
        blank=True
    )

    limited_supervision_frequency = models.IntegerField(
        choices=frequency_choices_2,
        widget=widgets.RadioSelect,
        label='How frequently do you use an autonomous AI agent that can execute multi-step tasks with limited supervision?'
    )

    multiple_agents_frequency = models.IntegerField(
        choices=frequency_choices_2,
        widget=widgets.RadioSelect,
        label='How frequently do you run workflows involving multiple interacting AI agents?'
    )

    autonomy_recommendations = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Recommending actions'
    )

    autonomy_drafting = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Drafting content'
    )

    autonomy_information = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Searching and collecting information'
    )

    autonomy_workflow = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Executing a workflow with approval checkpoints'
    )

    autonomy_applications = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Acting across multiple applications'
    )

    autonomy_messages = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Sending messages or emails on my behalf'
    )

    autonomy_decisions = models.IntegerField(
        choices=autonomy_choices,
        widget=widgets.RadioSelect,
        label='Making decisions without prior confirmation'
    )

class GenAIUsage(Page):
    form_model = 'player'
    form_fields = [
        'genai_usage_tools',
        'genai_usage_others',
        'genai_writing_assistance',
        'genai_brainstorming_ideation',
        'genai_summarizing_articles',
        'genai_coding_programming',
        'genai_translation_language',
        'genai_creating_visuals',
        'genai_research_search',
        'genai_planning_projects',
        'genai_learning_exam_prep',
        'genai_automating_tasks',
        'interaction_style',
        'interaction_style_other',
    ]

    @staticmethod
    def error_message(player, values):
        tools_string = values['genai_usage_tools']

        if not tools_string:
            return "Please select at least one option."

        tools_list = tools_string.split(',')

        if 'I currently do not use such tools' in tools_list and len(tools_list) > 1:
            return "You cannot select 'I currently do not use such tools' alongside other tools."

        if 'Other' in tools_list and not values['genai_usage_others']:
            return "Please specify the other tool you use."

class AutonomousAgentUsage(Page):
    form_model = 'player'
    form_fields = [
        'limited_supervision_frequency',
    ]

page_sequence = [
    GenAIUsage,
    AutonomousAgentUsage,
]