# SPDX-FileCopyrightText: Copyright (c) 2026, NVIDIA CORPORATION & AFFILIATES.
# All rights reserved.
# SPDX-License-Identifier: Apache-2.0

from types import SimpleNamespace

from auto_ontology.retrieval.text_to_sql.agents.response import ResponseAgent


def test_final_response_includes_assumptions():
    agent = ResponseAgent()
    llm_response = SimpleNamespace(
        thought='"recently" means the last 30 days, because no window was given.',
        sql_code="SELECT 1",
        response="Counts rows from the last 30 days.",
    )
    state = {
        "messages": [],
        "path_state": {
            "sql_generation_result": llm_response,
            "sql_columns": ["count"],
            "sql_response_from_db": [{"count": 1}],
            "custom_analyses_used": [],
        },
    }

    result = agent.execute(state)
    final = result["path_state"]["final_response"]

    assert final["assumptions"] == llm_response.thought
