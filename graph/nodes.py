# nodes.py

from pooh_assistant import PoohAssistant

pooh = PoohAssistant()


def supervisor_node(state):

    user_input = state["user_input"]

    decision = pooh.supervisor.decide(user_input)

    state["decision"] = decision

    return state


def tutor_node(state):

    user_input = state["user_input"]

    mode = state.get("mode", "story")

    response = pooh.tutor_agent.teach(
        question = user_input,
        mode = mode
        )

    pooh.memory_agent.remember(user_input, response)

    state["response"] = response

    return state


def task_node(state):

    user_input = state["user_input"]

    if "add" in user_input:

        task_text = user_input.replace("task add", "").strip()

        response = pooh.task_agent.add_task(task_text)

    else:

        response = str(pooh.task_agent.get_tasks())

    state["response"] = response

    return state


def memory_node(state):

    memories = pooh.memory_agent.get_recent()

    state["response"] = str(memories)

    return state