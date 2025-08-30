#!/usr/bin/python

import os
from datetime import datetime


date = datetime.today().strftime('%m-%d %H:%M')

git_add = 'git add .'
git_commit = f'git commit -m "This is an auto commit made: {date}'
git_push = 'git push origin main'

os.system(git_add)
os.system(git_commit)
os.system(git_push)