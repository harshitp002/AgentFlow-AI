from app.graph.workflow import graph


result = graph.invoke({

    "question":

    "Compare LangGraph and CrewAI."
})

print(result["review"])