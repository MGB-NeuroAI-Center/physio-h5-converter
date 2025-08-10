import os
import h5py
import dotenv
import json
import ipdb
import numpy as np

# =*= hdf5 traversal options =*=
# =*= traverse hd5 file groups, datasets, and attributes =*=
def get_hier(name, obj):
    print(f"{name} ({type(obj)})")
    for key, val in obj.attrs.items():
        print(f"attr::{key}:{val}")

# =*= traversse bedmaster only =*=
def log_bedmaster_hier(h5):

    grp, grp_attrs = [], []
    sgrp, sgrp_attrs = [], []
    ssgrp, ssgrp_attrs = [], []
    dset, dset_attrs = [], []

    g_types = h5.keys()
    grp.append(list(g_types))

    for g in g_types: # groups: just 'bedmaster'

        grp_attrs.append(dict(h5[g].attrs))

        sg_types = h5[g].keys()

        sgrp.append(list(sg_types))

        for sg in sg_types: # subgroups: 'vitals' and 'waveforms'

            sgrp_attrs.append(dict(h5[g][sg].attrs))

            ssg_types = h5[g][sg].keys()

            ssgrp.append(list(ssg_types))

            dset_sub = []
            for ds in ssg_types: # datasets: attrs here

                ssgrp_attrs.append(dict(h5[g][sg][ds].attrs))

                ds_types = h5[g][sg][ds].keys()

                dset_sub.append(list(ds_types))

                for sds in ds_types: # should be empty

                    dset_attrs.append(dict(h5[g][sg][ds][sds].attrs))

            dset.append(dset_sub)

    # =*= check for other-level attrs =*=
    if all(d == {} for d in dset_attrs):
        print("\nno attrs for dataset-level")

    if all(d == {} for d in sgrp_attrs):
        print("\nno attrs for subgroup-level\n")

    unique_ssgrp_attrs = []
    for attr in ssgrp_attrs:
        unique_ssgrp_attrs.append(list(attr.keys()))

    unique_ssgrp_attrs = [list(tup) for tup in set(tuple(curr_dset) for curr_dset in unique_ssgrp_attrs)]

    if len(unique_ssgrp_attrs) == 1:
        print(f"same attributes shared for all subgroups:\n{unique_ssgrp_attrs}")

    # =*= check for consistency of datasets under all subgroups of one group =*=
    unique_dsets = [[list(tup) for tup in set(tuple(curr_dset) for curr_dset in sdset)] for sdset in dset]
    
    unique_dset_lens = [len(sdset) for sdset in unique_dsets]

    if sum(unique_dset_lens) != len(dset):
        print(f"datasets under each subgroup for one group not all same:\n{unique_dsets}")
    else:
        print(f"datasets under each subgroup for one group all same:\n{unique_dsets}")

    # =*= analytic count =*=
    print(f"{len(sgrp)} groups: {sgrp}")
    print(f"{[len(ssg) for ssg in ssgrp]} = {sum([len(ssg) for ssg in ssgrp])} subsubgroups: {ssgrp}")
    print(f"{unique_dset_lens} unique datasets per subsubgroup: {unique_dsets}")


# =*= recursive (any-level) hdf5 tree builder =*=
def insert_into_tree(tree, path_parts, obj):
    if not path_parts:
        return

    key = path_parts[0]
    rest = path_parts[1:]

    if key not in tree:
        tree[key] = {}

    if rest:
        insert_into_tree(tree[key], rest, obj)
    else:
        tree[key]["type"] = type(obj).__name__
        tree[key]["attrs"] = {k: v for k, v in obj.attrs.items()}

        if "bedmaster" in tree:
            if isinstance(tree['bedmaster']['attrs']['completed'], np.bool):
                tree['bedmaster']['attrs']['completed'] = -1 # placeholder

        if "scale_factor" in tree[key]["attrs"]:
            if isinstance(tree[key]["attrs"]["scale_factor"], np.int64):
                tree[key]["attrs"]["scale_factor"] = tree[key]["attrs"]["scale_factor"].astype(np.float64)

def build_hdf5_tree(filename):

    tree = {}

    def visitor(name, obj):
        parts = name.strip('/').split('/')
        insert_into_tree(tree, parts, obj)

    with h5py.File(filename, 'r') as f:
        f.visititems(visitor)

    return tree

if __name__ == "__main__":

    # =*= init .env =*=
    dotenv.load_dotenv(f"{os.getcwd()}/config/.env", override=True)

    # =*= two functions for listing h5 structure =*=
    ONE_RAW_BEDMASTER_FILE = os.getenv("ONE_RAW_BEDMASTER_FILE")
    h5 = h5py.File(ONE_RAW_BEDMASTER_FILE, 'r')
    h5.visititems(get_hier)
    log_bedmaster_hier(h5)

    SAMP_CONVERTED_BEDMASTER_FILE = os.getenv("SAMP_CONVERTED_BEDMASTER_FILE")
    h5 = h5py.File(SAMP_CONVERTED_BEDMASTER_FILE, 'r')
    h5.visititems(get_hier)
    log_bedmaster_hier(h5)

    CONV_HD5_FILE = os.getenv("CONV_HD5_FILE")
    h5 = h5py.File(ONE_RAW_BEDMASTER_FILE, 'r')

    # =*= build hdf5 tree =*=
    ONE_RAW_BEDMASTER_FILE = os.getenv("ONE_RAW_BEDMASTER_FILE")
    tree_dict = build_hdf5_tree(ONE_RAW_BEDMASTER_FILE)

    HDF5_TREE_FILESAVE = os.getenv("HDF5_TREE_FILESAVE")
    with open(HDF5_TREE_FILESAVE, "w") as f:
        json.dump(tree_dict, f, indent=2)