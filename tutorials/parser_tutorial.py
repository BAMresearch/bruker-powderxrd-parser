import getpass

from bam_masterdata.cli.run_parser import RunParsers
from bam_masterdata.logger import logger
from pybis import Openbis

from bruker_powderxrd_parser.parser import BrukerPowderXRDParser

URL = "https://your-openbis-instance.com"  # openBIS URL
print(f"Connecting to openBIS instance at {URL}...")
openbis = Openbis(URL)
username = input("Username: ")
password = getpass.getpass("Password: ")
openbis.login(username, password, save_token=True)


# Define which parser to use and which files to parse
files_parser = {
    BrukerPowderXRDParser(): [
        "./tests/data/D6Pm/A52-B128-S_20-140_0.008_4s_17h_D6Pm.brml",
        "./tests/data/D8A/SRM1976b_260105_D8A_20-155_0.008_4s_19hm.brml",
        "./tests/data/D8D/Si-Std_SRM640d_D8D_20-97_7_16hm.brml",
    ]
}

# Run the parser
parsing = RunParsers(
    openbis=openbis,
    space_name="<SPACE-NAME>",
    project_name="<PROJECT-NAME>",
    collection_name="<COLLECTION-NAME>",  # optional
    files_parser=files_parser,
    logger=logger,
)


print("Starting parsing...")
parsing.run()
print("Done!")
