#!/usr/bin/env python

import platform
import sqlite3

DB_FILE = 'tmp.db'

NOOP, SHOW_NAMES, SHOW_FRIENDS, ADD_FRIEND, QUIT = range(5)


def user_input():
    action = NOOP
    while int(action) not in (SHOW_NAMES, SHOW_FRIENDS, ADD_FRIEND, QUIT):
        print('What would you like to do?')
        print('1. Show Names')
        print('2. Show Friends')
        print('3. Add Friend')
        print('4. Quit')
        action = int(input('> '))
    return action


def show_names(conn):
    c = conn.cursor()
    c.execute('SELECT name FROM Highschoolers ORDER BY name')
    for row in c :
        print(row[0])
    conn.commit()


def show_friends(conn):
    name = raw_input('Name? > ')
    c = conn.cursor()
    sql = """
        SELECT H2.name
        FROM Highschoolers as H1
            inner join Friends on H1.ssn = Friends.ssn1
            inner join Highschoolers as H2 on H2.ssn = Friends.ssn2
        where H1.name = '{}'
    """.format(name)
    c.execute(sql)
    for row in c.fetchall():
        print(row[0])
    conn.commit()


def add_friend(conn):
    name1 = raw_input('Name1? > ')
    name2 = raw_input('Name2? > ')


    c = conn.cursor()
    before_count = c.execute('SELECT count(*) from Friends').fetchone()[0]

    sql = """
        INSERT INTO Friends VALUES
            (
                (SELECT ssn FROM Highschoolers WHERE name = '{}'),
                (SELECT ssn FROM Highschoolers WHERE name = '{}')
            )
        """.format(name1, name2)
    c.executescript(sql)
    after_count =  c.execute('SELECT count(*) from Friends').fetchone()[0]
    conn.commit()
    print("Success" if before_count != after_count else "Fail")


def process_action(conn, action):
    print(action)
    if action == SHOW_NAMES:
        show_names(conn)
    elif action == SHOW_FRIENDS:
        show_friends(conn)
    elif action == ADD_FRIEND:
        add_friend(conn)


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

    action = user_input()
    while action != QUIT:
        process_action(conn, action)
        action = user_input()


if __name__ == '__main__':
    main()
