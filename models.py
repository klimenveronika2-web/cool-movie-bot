from pydantic import BaseModel , Field
class FilmModel(BaseModel):
    name: str = Field(max_length=100)
    rating: float = Field(ge=1 , le=10)
    actors: list[str]
    genre: str
    description : str = Field(... , max_length=1000)
    year: float 
"""class ^^^"""

"""actors lists that i couldnt put in the actual models (films) so i made them separately"""
actorslist1 = ["Daniel Radcliffe","Rupert Grint","Emma Watson","John Cleese","Robbie Coltrane","Warwick Davis","Richard Griffiths","Richard Harris","Ian Hart","John Hurt","Alan Rickman","Fiona Shaw","Maggie Smith","Julie Walters"]
actorslist2 = ["Breckin Meyer","Jennifer Love Hewitt","Stephen Tobolowsky","Bill Murray"]
actorslist3 = ["Emi Lo","Kaiji Tang","Alex Hom","Molly Zhang","Trina Nishimura","Reshel Mae","Monica Rial","Suzie Yeung","Bree Han","Ricco Fajardo"]

"""descriptions that i couldnt put in the actual models (films) so i made them separately"""
desc1 = ["Harry Potter and the Philosopher's Stone (also known as Harry Potter and the Sorcerer's Stone in the United States) is a 2001 fantasy film directed by Chris Columbus and produced by David Heyman, from a screenplay by Steve Kloves, based on the 1997 novel of the same name by J. K. Rowling. It is the first instalment in the Harry Potter film series. The film stars Daniel Radcliffe as Harry Potter, with Rupert Grint as Ron Weasley, and Emma Watson as Hermione Granger. Its story follows Harry's first year at Hogwarts School of Witchcraft and Wizardry as he discovers that he is a famous wizard and begins his formal wizarding education."]
desc2 = ["Garfield: The Movie is a 2004 American comedy film based on Jim Davis' comic strip Garfield. Directed by Peter Hewitt and written by Joel Cohen and Alec Sokolow, it stars Breckin Meyer as Jon Arbuckle, Jennifer Love Hewitt as Dr. Liz Wilson and features Bill Murray as the voice of Garfield, who was created with computer-generated imagery."]
desc3 = ["Apothecary Diaries is a historical mystery, drama, and romance series written by Natsu Hyūga, set in a fictional country inspired by Imperial China. It follows Maomao, a sharp-witted, poison-obsessed apothecary's daughter who is kidnapped from a district and sold into servitude at the Imperial Palace, where she uses her medical knowledge and deduction skills to solve palace mysteries and medical crises."]

"""models(films) that are the basic ones that are already there"""
Harry_Potter = FilmModel ("Harry Potter and the philosopher's stone" , 7.7 , actorslist1 , "Fantasy" , desc1 , 2001)
Garfield = FilmModel ("Garfield : The Movie" , 5.7 , actorslist2 , "Comedy" , desc2 , 2004)
Apothecary_Diaries = FilmModel("Apothecary Diaries" , 9 , actorslist3 , "Detective" , desc3 , 2023)