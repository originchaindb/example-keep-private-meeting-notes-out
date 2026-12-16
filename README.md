# Keep private meeting notes out

**Coworking spaces** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3602) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#keep-private-meeting-notes-out)

**What may a visitor see about the studio?** A front desk assistant needs to answer a location question without including internal notes in the model's input. A simple filter demonstrates the idea.

Imagine a librarian handing over only the visitor guide. The language model should never receive the staff instructions for this answer.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-keep-private-meeting-notes-out.git
cd example-keep-private-meeting-notes-out
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | audience | body |
| --- | --- | --- |
| A | public | studio on floor two |
| B | staff | studio key at desk |
| C | public | lounge on floor one |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.rooms` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, audience
FROM unishop.rooms
WHERE body LIKE '%studio%'
ORDER BY id;
```

Search for studio and inspect the labels. Two notes mention it, but they have different audiences.

### 2. Answer the question

```sql
SELECT id, body
FROM unishop.rooms
WHERE audience = 'public'
AND body LIKE '%studio%';
```

Keep only the public note. It tells visitors to go to floor two. The model receives just that line.

```json
[
  {
    "id": "A",
    "body": "studio on floor two"
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

Inspect how this project handles evidence before presenting an answer. The demonstration uses only the records in your practice table.

Install local inference with `python -m pip install -r model-requirements.txt`. On first use, the project downloads pinned public ONNX weights from Hugging Face. Computation runs locally on the CPU without a model API key. The sample database receives the records and, for image search, the derived vectors. Treat generated language as a draft and compare it to the original source. See the [CLIP model](https://huggingface.co/Xenova/clip-vit-base-patch32) and [FLAN-T5 model](https://huggingface.co/Xenova/flan-t5-small) for model details.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

Use enforceable database permissions in a real app. A filter in an example is only one part of access control.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
