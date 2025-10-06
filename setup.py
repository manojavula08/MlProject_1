from setuptools import  find_packages, setup
from typing import List


def dependencies(file_path) -> List:
    with open(file_path) as file:
        requirements = file.readlines()
        requirements = [ req.replace("\n", " ") for req in requirements if req not in ('-e .')]
        # if '-e .' in requirements:
        #     requirements.remove('-e .')
    return requirements

setup( name= 'MlProject_1',
        version= '0.0.1',
        author= 'Manoj avula',
        author_email= 'manojavula13@gmail.com',
        packages= find_packages(),
        install_requires= dependencies('requirements.txt')

)