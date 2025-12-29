from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from typing import List, Optional
import os

from crewai_formulation.tools import (
    StrategyTool, 
    RetrieverTool, 
    ExtractorTool, 
    GeneratorTool,
    IteratorTool
)


@CrewBase
class FormulationCrew:
    """Formulation Agent Crew - 5 agents matching LangGraph"""
    
    _base_dir = os.path.dirname(os.path.abspath(__file__))
    agents_config = os.path.join(_base_dir, 'config', 'agents.yaml')
    tasks_config = os.path.join(_base_dir, 'config', 'tasks.yaml')

    _llm = LLM(
        model="ollama/llama3.2",
        base_url="http://localhost:11434"
    )
    
    @agent
    def strategy_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['strategy_analyst'],
            llm=self._llm,
            verbose=True,
            tools=[StrategyTool()],
            allow_delegation=False, 
            max_retry_limit=0,
            max_iter=3,
            cache=False,
            allow_code_execution=False
        )
    
    @agent
    def patent_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['patent_researcher'],
            llm=self._llm,
            verbose=True,
            tools=[RetrieverTool()],
            allow_delegation=False,
            max_retry_limit=0,
            max_iter=3,
            cache=False,
            allow_code_execution=False
        )
    
    @agent
    def formulation_extractor(self) -> Agent:
        return Agent(
            config=self.agents_config['formulation_extractor'],
            llm=self._llm,
            verbose=True,
            tools=[ExtractorTool()],
            allow_delegation=False,
            max_retry_limit=0,
            max_iter=3,
            cache=False,
            allow_code_execution=False
        )
    
    @agent
    def formulation_scientist(self) -> Agent:
        return Agent(
            config=self.agents_config['formulation_scientist'],
            llm=self._llm,
            verbose=True,
            tools=[GeneratorTool()],
            allow_delegation=False,
            max_retry_limit=0,
            max_iter=3,
            cache=False,
            allow_code_execution=False
        )
    
    @agent
    def refinement_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['refinement_specialist'],
            llm=self._llm,
            verbose=True,
            tools=[IteratorTool()],
            allow_delegation=False,
            max_retry_limit=0,
            max_iter=3,
            cache=False,
            allow_code_execution=False
        )
    
    @task
    def strategy_task(self) -> Task:
        return Task(
            config=self.tasks_config['strategy_task'],
            agent=self.strategy_analyst()
        )
    
    @task
    def retrieval_task(self) -> Task:
        return Task(
            config=self.tasks_config['retrieval_task'],
            agent=self.patent_researcher()
        )
    
    @task
    def extraction_task(self) -> Task:
        return Task(
            config=self.tasks_config['extraction_task'],
            agent=self.formulation_extractor()
        )
    
    @task
    def generation_task(self) -> Task:
        return Task(
            config=self.tasks_config['generation_task'],
            agent=self.formulation_scientist()
        )
    
    @task
    def refinement_task(self) -> Task:
        return Task(
            config=self.tasks_config['refinement_task'],
            agent=self.refinement_specialist()
        )
    
    @crew
    def crew(self) -> Crew:
        """Creates the 5-agent Formulation Crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
