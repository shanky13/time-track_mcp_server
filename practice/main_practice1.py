#Implementation


from practice.database_practice1 import init_db, init_table, employee_entries, get_project_total, add_entry, show_entry, update_description
import pprint as pp


def main():
    conn = init_db()

    try:
        init_table(conn)

        print(" Step 1: Till this step the default db and the table is made")

        all_entry , text_out = employee_entries(conn, "Asha")
        print(text_out)
        print("")


        print("Step 2: The entries for the employee Asha are as follows:")

        pp.pprint(all_entry)


        print("Step 3: Now we will get the total hours for the project 'Website Redesign'")

        project_total = get_project_total(conn, "Website Redesign")
        print(f"Total hours for project 'Website Redesign': {project_total}")



        print("Step 4: Now we will add a new entry for employee 'Mayank' in project 'Website Redesign'")

        add_entry(conn, "Mayank", "Website Redesign", "2026-09-10", 3.5, "API Practice")
        print("chdecking the entries for employee 'Mayank' after adding the new entry:")
        all_entries = show_entry(conn)
        #pp.pprint(all_entries[-1])
        pp.pprint(all_entries)

        print("Step 5: Now we will update the description for the entry with id 1")

        update_description(conn, 1, "Updated description")
        all_entries = show_entry(conn)
        pp.pprint(all_entries[0])

    finally:
        conn.close()


if __name__ == "__main__":
    #print(__file__)
    main()