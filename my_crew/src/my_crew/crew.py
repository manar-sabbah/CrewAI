from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class MyCrew():
    """MyCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def Lesson_planner(self) -> Agent:
        return Agent(
            config=self.agents_config['Lesson_planner'], # type: ignore[index]
            verbose=True
        )

    @agent
    def Quiz_Generator(self) -> Agent:
        return Agent(
            config=self.agents_config['Quiz_Generator'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def Teaching_Suggestions(self) -> Agent:
        return Agent(
            config=self.agents_config['Teaching_Suggestions'], # type: ignore[index]
            verbose=True
        )





    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def lesson_planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['lesson_planning_task'], # type: ignore[index]
            assigned_agent=self.Lesson_planner, # type: ignore[return-value]
            verbose=True,
            output_file="lesson_plan.md" # Example of structured output
        )
    
    @task
    def Quiz_creation_task(self) -> Task:
        return Task(
            config=self.tasks_config['Quiz_creation_task'], # type: ignore[index]
            assigned_agent=self.Quiz_Generator, # type: ignore[return-value]
            verbose=True,
            output_file="quiz.md" # Example of structured output
        )
    
    @task
    def teaching_suggestions_task(self) -> Task:    
        return Task(
            config=self.tasks_config['teaching_suggestions_task'], # type: ignore[index]
            assigned_agent=self.Teaching_Suggestions, # type: ignore[return-value]
            verbose=True,
            output_file="teaching_suggestions.md" # Example of structured output
        )


    @crew
    def crew(self) -> Crew:
        """Creates the MyCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
