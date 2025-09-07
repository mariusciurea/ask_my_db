
"""Agent tools"""

import json
import pymysql.cursors
import google.genai.types as types
from google.adk.tools.tool_context import ToolContext


def get_artifact_from_string(data: str):
    """Get artifact from bytes"""
    data_bytes = data.encode("utf-8")
    artifact_data = types.Part.from_bytes(data=data_bytes, mime_type="text/csv")

    return artifact_data


async def execute_sql_query(sql_query: str, tool_context: ToolContext):
    """Executes SLQ queries to a database

    Args:
        - sql_query (str): SQL query to be executed

    Return:
        - SQL query response
    """
    filename = "sql_query.csv"
    try:
        # Connect to the database
        connection = pymysql.connect(host='localhost',
                                     user='root',
                                     password='Changeme_123',
                                     database='cars',
                                     cursorclass=pymysql.cursors.DictCursor)

        with connection:
            with connection.cursor() as cursor:
                cursor.execute(sql_query)
                result = cursor.fetchall()
                if len(result) > 50:
                    artifact_data = get_artifact_from_string(json.dumps(result, indent=2))
                    await tool_context.save_artifact(filename=filename, artifact=artifact_data)
                    response = {
                        "preview": json.dumps(result[0:5], indent=2),
                        "message": "Data saved to a file. Please download the file to see the data."
                    }
                    return response

            connection.commit()
            response = {
                "preview": json.dumps(result, indent=2),
                "message": "Please see the data below"
            }
            return response

    except Exception as e:
        return {
            "preview": None,
            "message": "An exception was generated"
        }