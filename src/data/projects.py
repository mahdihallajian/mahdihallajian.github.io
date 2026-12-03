"""
Projects and Technical Initiatives Data.

HOW TO ADD A NEW PROJECT:
1. Place any images in `public/images/projects/`.
2. Copy one of the project dictionaries in `PROJECTS["items"]` below.
3. Give it a unique `slug` (used for `/projects/<slug>/`).
4. Set `"visible": True` and `"detail_page": True`.
5. Run `python build.py` or preview with `python serve.py`.

NOTE: Only documented facts from Mahdi's CV and background are included here.
Placeholder notes mark places where additional technical documentation or
real photographs can be added later.
"""

PROJECTS = {
    "eyebrow": "Selected Work",
    "title": "Projects & Initiatives",
    "intro": (
        "Initiatives spanning nationwide logistics infrastructure, applied "
        "robotics, machine learning, and mechatronic control—led by Ganje, "
        "whose operational challenges motivated my shift toward operations "
        "research and optimization."
    ),
    "items": [
        {
            "slug": "ganje",
            "title": "Ganje — Smart Lockers & PUDO Network",
            "short_description": (
                "Iran's first nationwide smart locker and Pick-up/Drop-off "
                "(PUDO) network, built from initial concept and hardware/software "
                "prototyping to over 300 lockers and 6 million parcel deliveries."
            ),
            "category": "Logistics Systems & Technology Venture",
            "role": "Co-Founder, Innovation Manager (CIO), Board Member & Developer",
            "period": "July 2019 – Present",
            "featured": True,
            "visible": True,
            "detail_page": True,
            "image": "/images/projects/ganje-network.svg",
            "image_alt": "Schematic placeholder illustrating Ganje's smart locker and PUDO parcel network",
            "image_is_placeholder": True,
            "highlights": [
                "Deployed 300+ smart lockers across 10 provinces in Iran.",
                "Facilitated more than 6 million parcel deliveries.",
                "Secured approximately $1M in venture funding.",
                "Established partnerships with Digikala and the Iran National Post.",
            ],
            "tags": [
                "Smart Lockers",
                "Last-Mile Logistics",
                "PUDO Network",
                "Hardware & Software",
                "Operations Scaling",
            ],
            "external_links": [
                {
                    "label": "Ganje Website",
                    "url": "https://ganje.net/en",
                }
            ],
            "detail": {
                "overview": (
                    "Ganje is Iran's first smart locker and Pick-up/Drop-off "
                    "(PUDO) parcel network. Starting from ideation and business "
                    "validation, the team designed, prototyped, tested, "
                    "manufactured, and scaled both the connected locker "
                    "hardware and the operational software platform required to "
                    "support nationwide parcel handoffs."
                ),
                "motivation": (
                    "Last-mile parcel delivery faces recurring bottlenecks "
                    "around failed home deliveries, fragmented courier routing, "
                    "and uneven geographic demand. Building Ganje addressed "
                    "those bottlenecks through consolidated pickup points—and "
                    "operating the network at scale directly motivated my "
                    "academic interest in Operations Research, capacity "
                    "management, routing algorithms, and management sciences."
                ),
                "role_details": [
                    "Co-founded the venture and contributed across product development, technology, operations, and business development.",
                    "Participated in hardware and software prototyping, testing, manufacturing coordination, and network scale-up.",
                    "Served as Innovation Manager (CIO), Board Member, and Developer.",
                ],
                "technical_approach": (
                    "Work spanned end-to-end system lifecycle stages: idea "
                    "generation, business validation, hardware and software "
                    "design and prototyping, testing, manufacturing, and "
                    "multi-province operational deployment. Specific internal "
                    "system architectures are omitted pending formal technical "
                    "write-ups."
                ),
                "outcomes": [
                    "More than 300 smart lockers deployed across 10 provinces.",
                    "Over 6 million parcel deliveries facilitated.",
                    "Approximately $1M in funding secured.",
                    "Strategic delivery partnerships with Digikala and the Iran National Post.",
                ],
                "gallery": [
                    {
                        "src": "/images/projects/ganje-network.svg",
                        "alt": "Schematic placeholder for Ganje smart locker network",
                        "caption": "Placeholder visual — replace with photographs of Ganje locker deployments.",
                    }
                ],
                "references": [
                    {
                        "label": "Ganje Official Website",
                        "url": "https://ganje.net/en",
                    }
                ],
                "pending_note": (
                    "Additional photographs of deployed locker stations and "
                    "system-level documentation can be added here when available."
                ),
            },
        },
        {
            "slug": "puppet-robot",
            "title": "Remote Controlled Puppet Robot",
            "short_description": (
                "Mechatronic design and deep learning pose-detection system "
                "for an interactive puppet robot that imitates a manually "
                "driven puppet to engage children with autism."
            ),
            "category": "Robotics & Applied Deep Learning",
            "role": "Co-Author & Mechanism Designer",
            "period": "Published 2024 (IEEE ICRoM)",
            "featured": False,
            "visible": True,
            "detail_page": True,
            "image": "/images/projects/puppet-robot.svg",
            "image_alt": "Schematic placeholder showing pose detection and robotic puppet actuation",
            "image_is_placeholder": True,
            "highlights": [
                "Designed the mechanism of a toy robot imitating a manually driven puppet.",
                "Used deep learning pose detection to mirror human-driven puppet motion.",
                "Published in IEEE ICRoM 2024 (12th RSI International Conference on Robotics and Mechatronics).",
            ],
            "tags": [
                "Human-Robot Interaction",
                "Pose Detection",
                "Mechatronic Design",
                "IEEE ICRoM 2024",
            ],
            "external_links": [
                {
                    "label": "IEEE DOI",
                    "url": "https://doi.org/10.1109/ICROM64545.2024.10903519",
                }
            ],
            "detail": {
                "overview": (
                    "An interactive robotic system designed to engage children "
                    "with autism by replicating the expressive movements of a "
                    "manually operated puppet in real time using deep learning "
                    "pose detection."
                ),
                "motivation": (
                    "Socially assistive robotic toys can offer predictable, "
                    "engaging interaction channels for children with autism, "
                    "while intuitive manual puppetry allows therapists or "
                    "operators to guide expressive behavior naturally."
                ),
                "role_details": [
                    "Designed the mechanical/mechatronic mechanism of the toy puppet robot.",
                    "Co-authored the peer-reviewed IEEE ICRoM 2024 conference paper with H. Hamzeh, K. Shahroozi, A. Nabipour, P. Kazemi, M. Malek-Zahedi, and H. Moradi.",
                ],
                "technical_approach": (
                    "Combines a custom mechanical toy-puppet actuation mechanism "
                    "with a deep learning pose-detection pipeline that captures "
                    "the motion of a manually driven reference puppet and maps "
                    "it to remote robotic control."
                ),
                "outcomes": [
                    "Peer-reviewed publication: 2024 12th RSI International Conference on Robotics and Mechatronics (ICRoM), IEEE.",
                    "DOI: 10.1109/ICROM64545.2024.10903519.",
                ],
                "gallery": [
                    {
                        "src": "/images/projects/puppet-robot.svg",
                        "alt": "Schematic placeholder for the Remote Controlled Puppet Robot",
                        "caption": "Placeholder visual — replace with prototype photograph or paper figure.",
                    }
                ],
                "references": [
                    {
                        "label": "IEEE Xplore / DOI Record",
                        "url": "https://doi.org/10.1109/ICROM64545.2024.10903519",
                    }
                ],
                "pending_note": (
                    "Prototype photos and detailed mechanism diagrams can be "
                    "attached once cleared for web publication."
                ),
            },
        },
        {
            "slug": "crawler-robot",
            "title": "Self-learning Crawler Robot",
            "short_description": (
                "Mechanical design and reinforcement learning training of a "
                "crawler robot that discovers forward locomotion gaits through "
                "trial-and-error interaction."
            ),
            "category": "Robotics & Reinforcement Learning",
            "role": "Designer & ML Developer",
            "period": "Academic Project",
            "featured": False,
            "visible": True,
            "detail_page": True,
            "image": "/images/projects/crawler-robot.svg",
            "image_alt": "Schematic placeholder showing a multi-link crawler robot learning forward motion",
            "image_is_placeholder": True,
            "highlights": [
                "Designed the crawler robot platform.",
                "Trained locomotion policy using reinforcement learning to crawl forward autonomously.",
            ],
            "tags": [
                "Reinforcement Learning",
                "Robotics",
                "Locomotion",
            ],
            "external_links": [],
            "detail": {
                "overview": (
                    "A robotics and machine learning project focused on "
                    "designing a crawler robot and training it to learn how to "
                    "propel itself forward using reinforcement learning."
                ),
                "motivation": (
                    "Rather than hard-coding fixed joint trajectories, "
                    "reinforcement learning enables a physical or simulated "
                    "mechanism to discover effective crawling gaits directly "
                    "from reward feedback."
                ),
                "role_details": [
                    "Designed the crawler robot configuration and control setup.",
                    "Trained the forward-crawling policy using reinforcement learning.",
                ],
                "technical_approach": (
                    "Formulated forward locomotion as a sequential decision "
                    "problem where the crawler explores joint actions and learns "
                    "coordinated movement policies via reinforcement learning."
                ),
                "outcomes": [
                    "Demonstrated autonomous learning of forward crawling behavior.",
                ],
                "gallery": [
                    {
                        "src": "/images/projects/crawler-robot.svg",
                        "alt": "Schematic placeholder for Self-learning Crawler Robot",
                        "caption": "Placeholder visual — replace with hardware photo or training curve.",
                    }
                ],
                "references": [],
                "pending_note": (
                    "Exact reward formulation, training curves, and hardware "
                    "photos can be added here when documented."
                ),
            },
        },
        {
            "slug": "monte-carlo-localization",
            "title": "Mobile Robot Localization Using Monte Carlo Algorithm",
            "short_description": (
                "Controller implementation for an E-puck mobile robot "
                "performing probabilistic localization inside a maze using "
                "particle filter methods."
            ),
            "category": "Robotics & Probabilistic Estimation",
            "role": "Robotics Software Developer",
            "period": "Academic Project",
            "featured": False,
            "visible": True,
            "detail_page": True,
            "image": "/images/projects/mcl-robot.svg",
            "image_alt": "Schematic placeholder showing particle filter localization inside a maze",
            "image_is_placeholder": True,
            "highlights": [
                "Implemented an E-puck mobile robot controller.",
                "Applied Monte Carlo Localization (particle filtering) for maze pose estimation.",
            ],
            "tags": [
                "Monte Carlo Localization",
                "Particle Filter",
                "E-puck",
                "Autonomous Navigation",
            ],
            "external_links": [],
            "detail": {
                "overview": (
                    "Implementation of a mobile robot controller enabling an "
                    "E-puck differential-drive robot to estimate its position "
                    "and orientation within a known maze using Monte Carlo "
                    "Localization (particle filters)."
                ),
                "motivation": (
                    "Accurate global localization from noisy odometry and "
                    "proximity sensing is fundamental to autonomous mobile "
                    "robotics in structured indoor environments."
                ),
                "role_details": [
                    "Implemented the robot controller and particle-filter localization pipeline for the E-puck platform.",
                ],
                "technical_approach": (
                    "Maintained a weighted particle distribution over possible "
                    "robot poses in the maze, updating particle predictions via "
                    "motion updates, sensor likelihood weighting, and "
                    "resampling."
                ),
                "outcomes": [
                    "Enabled reliable maze localization on the E-puck robot controller.",
                ],
                "gallery": [
                    {
                        "src": "/images/projects/mcl-robot.svg",
                        "alt": "Schematic placeholder for Monte Carlo Localization",
                        "caption": "Placeholder visual — replace with simulation or maze trajectory capture.",
                    }
                ],
                "references": [],
                "pending_note": (
                    "Sensor specs, convergence plots, and repository link can "
                    "be added once organized for public release."
                ),
            },
        },
        {
            "slug": "ball-and-wheel-control",
            "title": "Ball and Wheel Control System",
            "short_description": (
                "Real-time closed-loop position control of a ball balanced on "
                "a rotating wheel using computer-vision feedback and a PID "
                "controller."
            ),
            "category": "Control Systems & Computer Vision",
            "role": "Control & Vision Developer",
            "period": "Academic Project",
            "featured": False,
            "visible": True,
            "detail_page": True,
            "image": "/images/projects/ball-wheel.svg",
            "image_alt": "Schematic placeholder illustrating PID control and vision feedback on a ball-and-wheel rig",
            "image_is_placeholder": True,
            "highlights": [
                "Measured ball position in real time through image processing.",
                "Stabilized ball position on a rotating wheel using a PID feedback controller.",
            ],
            "tags": [
                "PID Control",
                "Image Processing",
                "Mechatronics",
            ],
            "external_links": [],
            "detail": {
                "overview": (
                    "A classic unstable mechatronic benchmark system designed "
                    "to balance and regulate the position of a ball atop a "
                    "motorized wheel by combining visual tracking with PID "
                    "feedback control."
                ),
                "motivation": (
                    "Balancing a ball on a curved wheel provides an instructive "
                    "testbed for integrating non-contact optical sensing with "
                    "real-time closed-loop control."
                ),
                "role_details": [
                    "Developed the image-processing pipeline for ball localization and tuned the PID control loop.",
                ],
                "technical_approach": (
                    "Camera frames are processed to extract the ball's position "
                    "relative to the wheel's top equilibrium point, feeding "
                    "a PID controller that adjusts wheel actuation to maintain "
                    "stability."
                ),
                "outcomes": [
                    "Closed-loop visual tracking and PID stabilization of the ball on the wheel.",
                ],
                "gallery": [
                    {
                        "src": "/images/projects/ball-wheel.svg",
                        "alt": "Schematic placeholder for Ball and Wheel Control System",
                        "caption": "Placeholder visual — replace with experimental rig photo or step-response plot.",
                    }
                ],
                "references": [],
                "pending_note": (
                    "Hardware photographs and controller response plots can be "
                    "added here later."
                ),
            },
        },
        {
            "slug": "vibrating-system-monitoring",
            "title": "Live Condition Monitoring of a Vibrating System",
            "short_description": (
                "Online structural condition monitoring system measuring real-time "
                "vibrations of smart structures using MEMS accelerometer sensors."
            ),
            "category": "Mechatronics & Instrumentation",
            "role": "Instrumentation & Monitoring Developer",
            "period": "Academic Project",
            "featured": False,
            "visible": True,
            "detail_page": True,
            "image": "/images/projects/vibration-monitoring.svg",
            "image_alt": "Schematic placeholder showing MEMS accelerometer sensing and live vibration waveform",
            "image_is_placeholder": True,
            "highlights": [
                "Acquired live structural vibration measurements via MEMS accelerometers.",
                "Built online condition monitoring for smart structures.",
            ],
            "tags": [
                "MEMS Accelerometer",
                "Condition Monitoring",
                "Smart Structures",
                "Instrumentation",
            ],
            "external_links": [],
            "detail": {
                "overview": (
                    "An online condition monitoring implementation that captures "
                    "and tracks live vibration signals from smart structures "
                    "using MEMS accelerometer instrumentation."
                ),
                "motivation": (
                    "Continuous vibration monitoring helps detect structural "
                    "changes early in mechanical systems without interrupting "
                    "operation."
                ),
                "role_details": [
                    "Built the sensor acquisition and online monitoring workflow using MEMS accelerometers.",
                ],
                "technical_approach": (
                    "Interfaced MEMS accelerometers with the vibrating smart "
                    "structure to sample and monitor structural vibration "
                    "behavior online in real time."
                ),
                "outcomes": [
                    "Working online vibration monitoring pipeline for smart structures.",
                ],
                "gallery": [
                    {
                        "src": "/images/projects/vibration-monitoring.svg",
                        "alt": "Schematic placeholder for Live Condition Monitoring of a Vibrating System",
                        "caption": "Placeholder visual — replace with lab setup photo or vibration spectrum.",
                    }
                ],
                "references": [],
                "pending_note": (
                    "Experimental setup images and frequency-domain results can "
                    "be added when available."
                ),
            },
        },
    ],
}
