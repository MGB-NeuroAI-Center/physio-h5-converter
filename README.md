# physio-h5-converter

MGB code to convert Bedmaster .hd5 waveform files to one standard.

Conversion aims to:
1. retain Bedmaster compression;
2. flatten Bedmaster .hd5 structure

In this process, conversion will:
1. reduce footprint in centralized storage without compromising data quality (precision);
2. ensure ease of partial memory access for other users due to sheer file size;
3. minimize read/write operation runtimes, especially across networks.

Current conversion uses user's local drive as a way to minimize operations across MGB's limited VPN bandwidth. Therefore, conversion is handled locally and only file migration may involve the network.

## Table of contents
[Prerequisites](#prerequisites)

[Setup](#setup)

[Usage](#usage)

[Project Structure](#project-structure)

[Data Requirements](#data-requirements)

[Development](#development)

[Contributing](#contributing)

[License](#license)

[Acknowledgements](#acknowledgements)

[Contact](#contact)


## Prerequisites
1. _Python_ 3.13+

2. Bedmaster network drive access. The code has been tested and validated on Bedmaster .hd5 at MGB, and should be tuned to each site.

## Setup
1. Clone this repo: ```git clone https://github.com/MGB-NeuroAI-Center/physio-h5-converter.git```
2. Build environment with: ```mamba env create -f environment.yml``` located in ```config/```. Adjust prefix in .yml to desired user path.

## Usage

Specify variable paths in .env:
- path access to Bedmaster filepaths
- drive prefix to search Capsule network drive
- filesaves for processed Bedmaster files and batches

Run main ```convert_wf.ipynb``` or .hd5 inspector ```struct_h5.py```

### Common use cases
1. Build dictionary of unique scaling factors from list of Bedmaster files:
```
get_scaling_factors(bedmaster_filepaths)
```

2. Process singular Bedmaster file:
```
to_std_hdf5(bedmaster_file, filesave) # specify filesave in .env
```

3. Batch-process Bedmaster files:
```
process_files(HDF5_CONVERTED_DIR, HDF5_CONVERTED_GOOD_DIR, HDF5_RAW_GOOD_DIR, HDF5_CONVERTED_BAD_DIR, HDF5_RAW_BAD_DIR, bedmaster_raw_file_paths, df_lim=.2)
```

4. Move batch of converted files to proper drive and clean local storage:
```
move_batch(BATCH_DIR, HDF5_CONVERTED_GOOD_DIR, HDF5_RAW_GOOD_DIR, folder="2025")
```

5. Calculate basic statistics for one converted .hd5 file:
```
statistics = calculate_statistics(file_path, vectors)
```

## Project structure
```
physio-h5-converter/
├── src/                                # source code
│   ├── convert_wf.py                   # Jupyter-formatted approach for batch converting Bedmaster files
│   └── struct_h5.py                    # elaborate structure of raw and converted Bedmaster .hd5 files
├── data/
│   ├── bedmaster_converted/
│   │   ├── bad/                        # Bedmaster files not successfully converted 
│   │   ├── good/                       # Bedmaster files successfully converted
│   │   └── checklist_b.json            # batch log of successfully converted Bedmaster .hd5 files
│   ├── bedmaster_raw/
│   │   ├── bad/                        # Bedmaster files not successfully converted
│   │   └── good/                       # Bedmaster files successfully converted
│   └── cohort_filepaths/
│       └── convert-bedmaster.csv       # patient cohort of Bedmaster filepaths to be converted 
├── config/                             # configuration files
│   ├── .env.example                    # template for script arguments
│   ├── .env                            # environment variables
│   └── environment.yml                 # template for packages setup
├── README.md                           # this file
├── CHANGELOG.md                        # version history
├── LICENSE                             # license info
└── .gitignore                          # Git ignore rules
```

## Configuration
Refer to ```config/env.example```

## Data requirements
**Input**:
- convert-bedmaster.csv: must a .csv of one 'FILE_PATH' column, loaded as ```BEDMASTER_FILES``` in .env
- refer to ```docs/bedmaster-hd5-tree.md``` for the Bedmaster .hd5 file structure
- filesave locations (set in .env)

**Output**:
- Converted .hd5 files

## Development
Reach out to project maintainer for guidelines and data access.

## Contributing
1. Fork the repository
2. Create feature branch (```git checkout -b feature/new-branch```)
3. Commit changes (```git commit -m "add new feature"```)
4. Push to branch (```git push origin feature/new-feature```)
5. Open Pull Request (*PR*)

## License
This project is licensed under the **Attribution Non-Commercial 4.0 International License** - see the LICENSE file for details.

Copyright (c) 2025 The General Hospital Corporation

## Acknowledgements
Thank you to all those in the NeuroAI Center who contributed to this project.

## Contact
- Maintainer/Issues: Jackie at jale8[at]mgh[dot]harvard[dot]edu with any questions and feedback!
- Team: MGB NeuroAI Center at mgb[dot]neuroai[at]partnershealthcare[dot]onmicrosoft[dot]com
---
Last updated: 8.10.25 | Version: 1.0