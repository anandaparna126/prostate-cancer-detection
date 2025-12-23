import nibabel as nib
import numpy as np

mask_path = r"D:\Report-Guided-Annotation-main\tests\output\ProstateX-0000_07-07-2011-NA-MR prostaat kanker detectie WDSmc MCAPRODETW-05711.nii.gz"

mask = nib.load(mask_path)
data = mask.get_fdata()

print("Unique values in mask:", np.unique(data))
print("Total lesion voxels:", np.sum(data > 0))
