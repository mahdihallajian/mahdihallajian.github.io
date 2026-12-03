"""
Academic Publications Data.

HOW TO ADD A NEW PUBLICATION:
Copy the dictionary inside `PUBLICATIONS["items"]`, add your new entry at the
top (newest first), and run `python build.py` or `python serve.py`.
"""

PUBLICATIONS = {
    "eyebrow": "Peer-Reviewed Research",
    "title": "Publications",
    "intro": "",
    "items": [
        {
            "id": "hamzeh2024puppet",
            "year": 2024,
            "title": (
                "Design of a Remote Controlled Puppet Robot Imitating a Manual "
                "Driven Puppet Using Deep Learning Pose Detection"
            ),
            "authors": [
                "H. Hamzeh",
                "K. Shahroozi",
                "A. Nabipour",
                "P. Kazemi",
                "M. Malek-Zahedi",
                "M. Hallajian",
                "H. Moradi",
            ],
            "highlight_author": "M. Hallajian",
            "venue": (
                "2024 12th RSI International Conference on Robotics and "
                "Mechatronics (ICRoM), IEEE"
            ),
            "doi": "10.1109/ICROM64545.2024.10903519",
            "doi_url": "https://doi.org/10.1109/ICROM64545.2024.10903519",
            # Optional: links directly to the corresponding project detail page
            # when `FEATURES["project_detail_pages"]` is True.
            "project_slug": "puppet-robot",
            "summary": (
                "Presents the mechanical design and deep learning pose-detection "
                "control architecture for a remote-controlled toy puppet robot "
                "that imitates a manually driven puppet to interact with "
                "children with autism."
            ),
            "bibtex": (
                "@INPROCEEDINGS{hamzeh2024puppet,\n"
                "  author={Hamzeh, H. and Shahroozi, K. and Nabipour, A. and "
                "Kazemi, P. and Malek-Zahedi, M. and Hallajian, M. and Moradi, H.},\n"
                "  booktitle={2024 12th RSI International Conference on Robotics "
                "and Mechatronics (ICRoM)},\n"
                "  title={Design of a Remote Controlled Puppet Robot Imitating a "
                "Manual Driven Puppet Using Deep Learning Pose Detection},\n"
                "  year={2024},\n"
                "  publisher={IEEE},\n"
                "  doi={10.1109/ICROM64545.2024.10903519}\n"
                "}"
            ),
        },
        # Template for future publications:
        # {
        #     "id": "hallajian2026example",
        #     "year": 2026,
        #     "title": "Paper Title Here",
        #     "authors": ["M. Hallajian", "Co-Author Name"],
        #     "highlight_author": "M. Hallajian",
        #     "venue": "Conference or Journal Name",
        #     "doi": "10.xxxx/xxxxx",
        #     "doi_url": "https://doi.org/10.xxxx/xxxxx",
        #     "project_slug": "",
        #     "summary": "Brief one-sentence summary of the paper.",
        #     "bibtex": "@article{...}",
        # },
    ],
}
