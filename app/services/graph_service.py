import time

from app.graph.workflow import graph


class GraphService:

    @staticmethod
    def run(question: str):

        start = time.time()

        result = graph.invoke({

            "question": question

        })

        end = time.time()

        return {

            "answer": result["final_answer"],

            "execution_time": round(end - start, 2)

        }