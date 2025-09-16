# GitHub CLI Integration

import subprocess

def create_branch(branch_name):
    subprocess.run(["git", "checkout", "-b", branch_name])

def commit_changes(message):
    subprocess.run(["git", "add", "."])
    subprocess.run(["git", "commit", "-m", message])

def push_and_pr(branch_name, title, body):
    subprocess.run(["git", "push", "-u", "origin", branch_name])
    subprocess.run(["gh", "pr", "create", "--title", title, "--body", body])