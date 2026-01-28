refrences = [
    {
        "name":"Bedrich Sousedik",
        "email":"sousedik@umbc.edu",
        "quality":" interest and dedication towards mathematics"
    },
    {
        "name":"Kalman Nanes",
        "email":"knanes@umbc.edu",
        "quality":" interest and dedication towards mathematics"
    },
    {
        "name":"Osman Guler",
        "email":"guler@umbc.edu",
        "quality":" interest and dedication towards mathematics"
    },
    {
        "name":"Jeremy Dixon",
        "email":"jdixon@umbc.edu",
        "quality":" interest and dedication towards computer science"
    },
    {
        "name":"Katherine Radtke",
        "email":"kseley@umbc.edu",
        "quality":" research potential and academic interest "
    },
    {
        "name":"Stephen Freeland",
        "email":"freeland@umbc.edu",
        "quality":" my ability to facilitate coordination and ability to help consult on research papers"
    }
]



if __name__ == "__main__":
    mass = ""
    for ref in refrences:
        name = ref["name"].split()[1]
        quality = ref["quality"]
        main = f"""
Hi Dr. {name},

I hope your new year is off to a good start.

I am writing to ask if you would be willing to write a letter of recommendation for my upcoming REU applications. I have greatly appreciated your mentorship during my time here, and I believe you would be the best person to speak to my {quality}.

I am currently preparing several applications and would love to list you as a reference, provided you are comfortable doing so.

Looking forward to seeing you next term,

Aren

--------------------------------------------------------------------------------

        """
        mass += main
    with open("mass.md", "w") as file:
        file.write(mass)
