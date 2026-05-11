Setup

This project uses a Conda environment named veridoubt.

A Python environment is a clean workspace for one project’s packages, so this project does not interfere with other Python projects on the computer.
Create the environment
conda create -n veridoubt python=3.11
conda activate veridoubt
conda install -y pip
pip install jupyter pandas numpy tqdm python-dotenv
pip freeze > requirements.txt
Run sanity check
python src/sanity_check.py
If the sanity check prints a small table, the basic setup works.
Packages not installed yet

Do not install these yet:

* torch
* transformers
* datasets
* accelerate
* bitsandbytes
* peft
* trl
* gradio
* faiss
These will be installed later when we understand why each one is needed.
