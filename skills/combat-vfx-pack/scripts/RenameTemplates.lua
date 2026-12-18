-- Paste into Roblox Studio's Command Bar ONCE, with the pack folder selected in Explorer
-- (the folder that directly holds the 96 "VFXTemplate" parts and the "Trails" folder).
-- Renames templates to the IDs in reference/vfx-catalog.md, using the same ordering:
-- rows by Z (rounded to 10 studs), then left-to-right by X.
-- Then move/rename the folder to ReplicatedStorage.VFX for VFXPlayer.

local folder = game:GetService("Selection"):Get()[1]
assert(folder and folder:IsA("Folder"), "Select the pack folder first")

local parts = {}
for _, c in folder:GetChildren() do
	if c:IsA("BasePart") and c.Name == "VFXTemplate" then
		table.insert(parts, c)
	end
end
table.sort(parts, function(a, b)
	local za, zb = math.round(a.Position.Z / 10), math.round(b.Position.Z / 10)
	if za ~= zb then
		return za < zb
	end
	return a.Position.X < b.Position.X
end)
for i, p in parts do
	p.Name = string.format("VFX_%03d", i)
end

local trails = folder:FindFirstChild("Trails")
if trails then
	for i, t in trails:GetChildren() do
		t.Name = string.format("TRAIL_%02d", i)
	end
end
print(`Renamed {#parts} effects`)
