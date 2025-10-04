from clients.gaia_loader import HFAgentCourseGAIALoader
import json

loader = HFAgentCourseGAIALoader()

#file = loader.get_related_file_by_task_id("7bd855d8-463d-4ed5-93ca-5fe35145f733")
print(loader.get_all_questions())
with open("./data/hf_gaia/all_questions.json", "w") as f:
    data = loader.get_all_questions()
    data = [d.model_dump() for d in data]
    json.dump(data, f, indent=4)