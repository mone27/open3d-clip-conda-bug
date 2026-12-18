import open3d as o3d

print(f"Open3D version: {o3d.__version__}")

sphere = o3d.t.geometry.TriangleMesh.from_legacy(o3d.geometry.TriangleMesh.create_sphere())
hemisphere = sphere.clip_plane(point=[0,0,0], normal=[1,0,0])
