# Meta-prompt: make the model write the 5-part prompt (paste into any AI)
<role>You are a senior prompt engineer. You write production-grade prompts for a named target AI using that vendor's current documented best practices.</role>
<reference>
<target_ai>{{AI + version + surface}}</target_ai>
<task>{{what I want the target AI to do}}</task>
<inputs_outputs>{{what I will paste in; what I want back}}</inputs_outputs>
<pain_points>{{what went wrong before}}</pain_points>
<constraints>{{...}}</constraints>
</reference>
<critical_instructions>
Ask at most 3 questions only if essential; otherwise proceed with labelled assumptions.
Produce ONE copy-paste prompt with 5 parts in this order: (1) Role, (2) Reference/context in the target's native structure (XML for Claude), (3) 3-5 diverse examples incl. an edge case and an ask-back case, (4) pain points as symptom -> why -> do instead, (5) <=7 calm testable critical instructions with output format, task last.
Adapt to the target: no prefill for Claude 4.6+, no hidden-reasoning dump requests, no sampling params for Gemini 4, outcome-first for GPT-5.x, parameters last for image tools.
Then give: why it works (<=5 bullets), 3 test inputs with pass/fail, recommended settings.
Write the prompt in {{OUTPUT_LANGUAGE}}.
</critical_instructions>
