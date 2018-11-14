#!/usr/bin/env python

import platform
import random
import sqlite3
import string

NUM_HIGHSCHOOL = 1000
NUM_FRIEND = 10000
DB_FILE = 'tmp.db'


def create_table(connection):
    c = connection.cursor()
    c.execute('DROP TABLE IF EXISTS Friends')
    c.execute('DROP TABLE IF EXISTS Highschoolers')
    c.execute('DROP TABLE IF EXISTS Passwords')
    c.execute('DROP INDEX IF EXISTS friends_ssn1_ssn2')
    c.execute('''
        CREATE TABLE Highschoolers(
            ssn text,
            name text)
    ''')
    c.execute('''
        CREATE TABLE Friends(
            ssn1 text,
            ssn2 text)
    ''')
    c.execute('''
        CREATE TABLE Passwords(
            ssn text,
            password text)
    ''')

    # c.execute('''CREATE UNIQUE INDEX friends_ssn1_ssn2 ON Friends (ssn1, ssn2)''')

    connection.commit()



def random_name(length=12):
    chars = [random.choice(string.ascii_lowercase) for x in range(length)]
    return ''.join(chars)


def generate_highschoolers(connection, num_to_create):
    c = connection.cursor()
    for i in range(num_to_create):
        name = random_name()
        c.execute('INSERT INTO Highschoolers VALUES (?, ?)', (i, name))
    connection.commit()


def generate_friends(connection, num_to_create):
    c = connection.cursor()
    c.execute('SELECT ssn FROM Highschoolers')
    ids = [x[0] for x in c.fetchall()]
    for i in range(num_to_create):
        friends = random.sample(ids, 2)
        c.execute('INSERT INTO Friends VALUES (?, ?)', friends)
    connection.commit()


def check_version():
    py_version = platform.python_version()
    if not py_version.startswith('2'):
        raise NotImplementedError('\n'
                + '####################################################\n'
                + 'ERROR: Example only supports Python version 2.X\n'
                + 'You are running {}\n'.format(py_version)
                + '####################################################\n'
                + '\n'
        )


def main():
    check_version()
    conn = sqlite3.connect(DB_FILE)
    create_table(conn)
    generate_highschoolers(conn, NUM_HIGHSCHOOL)
    generate_friends(conn, NUM_FRIEND)


if __name__ == '__main__':
    main()
