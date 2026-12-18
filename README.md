# Open3D clip conda bug

Reproducible example to show how `clip_plane` fails when installed via conda-forge, but works when installed via pip.


conda:

```bash
❯ pixi run -e conda python clip_bug.py 
Open3D version: 0.20.0+47b4616
Traceback (most recent call last):
  File "/home/simone/dev/open3d-conda-bug/clip_bug.py", line 6, in <module>
    hemisphere = sphere.clip_plane(point=[0,0,0], normal=[1,0,0])
RuntimeError: [Open3D Error] (open3d::core::Tensor open3d::t::geometry::vtkutils::CreateTensorFromVtkCellArray(vtkCellArray*, bool)) /home/conda/feedstock_root/build_artifacts/bld/rattler-build_open3d_hc00492c_1796271009/work/cpp/open3d/t/geometry/VtkUtils.cpp:292: Cannot convert to Tensor. All cells must have the same size but first cell has size 3 and cell 62 has size 4
```

pypi:

```bash
❯ pixi run -e pypi python clip_bug.py 
Open3D version: 0.20.0
```