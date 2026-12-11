SWYNEX – Build Retrieval Pipeline

Project Overview

This project demonstrates a simulated Document Assistant Retrieval Pipeline using Python.

The main objective is to index text chunks from the supplied practice dataset and retrieve relevant document excerpts based on user queries.

Tools Used

Python

GitHub

CSV Dataset

TF-IDF based text retrieval

Python Standard Library


Input Dataset

The project uses the supplied practice-data.csv file containing 24 fictional records with five fields:

document_id

section

text

question

expected_answer


Workflow

1. Load the supplied CSV dataset.


2. Validate the required input fields.


3. Extract text from each document.


4. Split the input into searchable text chunks (one chunk per record).


5. Build a retrieval index using TF-IDF-style weighting.


6. Accept a user query.


7. Calculate similarity between the query and indexed text.


8. Retrieve and display the most relevant excerpts.



Validation

Three test cases were considered.

T01 – Normal Input

Expected: Retrieve the relevant Access document.

Observed: Relevant Access document retrieved.

Result: PASS

T02 – Empty Input

Expected: Return an empty result without crashing.

Observed: Empty result returned.

Result: PASS

T03 – Constraint Violation

Expected: Reject input with a missing required column.

Observed: Validation error displayed.

Result: PASS

Assumptions and Decisions

Only supplied fictional practice data is used.

Each record's text field is treated as one chunk.

Document IDs are preserved.

A local TF-IDF-style retrieval approach is used.

No external API or credentials are required.


Limitations

This is a basic lexical retrieval system.

It does not use advanced semantic embeddings.

Retrieval accuracy depends on matching words.

The project is a simulated demonstration, not a production system.


Conclusion

The retrieval pipeline successfully demonstrates text indexing and retrieval of relevant excerpts from the supplied fictional dataset.
