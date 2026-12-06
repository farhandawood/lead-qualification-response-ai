
from integrations.form_reader import get_form_submissions


submissions = get_form_submissions()

print("\n--- GOOGLE FORM SUBMISSIONS ---")
print("Total submissions:", len(submissions))

for submission in submissions:
    print("\nForm Row:", submission["row_number"])
    print(submission["lead"].model_dump_json(indent=2))
