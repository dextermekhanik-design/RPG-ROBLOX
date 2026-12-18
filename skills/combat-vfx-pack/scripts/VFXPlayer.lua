--!strict
-- VFXPlayer: plays templates from the 100+ Combat VFX Pack.
-- Put this ModuleScript in ReplicatedStorage and the pack folder at ReplicatedStorage.VFX
-- (renamed with RenameTemplates.lua so each template is VFX_001, VFX_002, ... and TRAIL_01 ...).
-- Run it on the CLIENT. The server should only fire a RemoteEvent with (name, cframe).
--
-- The pack uses the common emit-attribute convention on its emitters:
--   EmitCount     number of particles to :Emit()
--   EmitDelay     seconds before emitting
--   EmitDuration  if > 0, the emitter is Enabled for this many seconds instead of a single :Emit()
--   TimeScale_Start / TimeScale_End / TimeScale_Duration  tween of the emitter's TimeScale
-- Beams and Attachments may carry EmitDelay / EmitDuration too.

local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local VFXPlayer = {}

local templates = ReplicatedStorage:WaitForChild("VFX") :: Folder

local existing = Workspace:FindFirstChild("ActiveVFX")
local effectsFolder: Folder
if existing and existing:IsA("Folder") then
	effectsFolder = existing
else
	effectsFolder = Instance.new("Folder")
	effectsFolder.Name = "ActiveVFX"
	effectsFolder.Parent = Workspace
end

export type PlayOptions = {
	Color: Color3?, -- recolours emitters marked Recolor / Colorable / recolorable / customColor
	Scale: number?, -- multiplies particle Size
	AttachTo: BasePart?, -- weld the effect to a moving part (e.g. HumanoidRootPart)
	Lifetime: number?, -- override cleanup time
}

local function num(inst: Instance, attr: string, default: number): number
	local v = inst:GetAttribute(attr)
	return if typeof(v) == "number" then v else default
end

local function isRecolorable(inst: Instance): boolean
	for _, a in { "Recolor", "Colorable", "recolorable", "customColor" } do
		if inst:GetAttribute(a) ~= nil and inst:GetAttribute(a) ~= false then
			return true
		end
	end
	return false
end

local function scaleSequence(seq: NumberSequence, k: number): NumberSequence
	local pts = {}
	for _, p in seq.Keypoints do
		table.insert(pts, NumberSequenceKeypoint.new(p.Time, p.Value * k, p.Envelope * k))
	end
	return NumberSequence.new(pts)
end

local function find(name: string): Instance?
	local direct = templates:FindFirstChild(name)
	if direct then
		return direct
	end
	local trails = templates:FindFirstChild("Trails")
	return if trails then trails:FindFirstChild(name) else nil
end

-- Fires every emitter/beam in `root` following its attributes. Returns how long the effect lasts.
function VFXPlayer.Emit(root: Instance, opts: PlayOptions?): number
	local o: PlayOptions = opts or {}
	local longest = 0

	for _, d in root:GetDescendants() do
		if d:IsA("ParticleEmitter") then
			local pe = d
			if o.Color and isRecolorable(pe) then
				pe.Color = ColorSequence.new(o.Color)
			end
			if o.Scale and o.Scale ~= 1 then
				pe.Size = scaleSequence(pe.Size, o.Scale)
			end
			local delay = num(pe, "EmitDelay", 0)
			local duration = num(pe, "EmitDuration", 0)
			local count = num(pe, "EmitCount", 1)
			pe.Enabled = false

			local tsStart = pe:GetAttribute("TimeScale_Start")
			if typeof(tsStart) == "number" then
				pe.TimeScale = tsStart
				local tsEnd = num(pe, "TimeScale_End", tsStart)
				local tsDur = num(pe, "TimeScale_Duration", 0)
				task.delay(delay, function()
					TweenService:Create(pe, TweenInfo.new(tsDur), { TimeScale = tsEnd }):Play()
				end)
			end

			task.delay(delay, function()
				if not pe.Parent then
					return
				end
				if duration > 0 then
					pe.Enabled = true
					task.delay(duration, function()
						pe.Enabled = false
					end)
				else
					pe:Emit(count)
				end
			end)
			longest = math.max(longest, delay + duration + pe.Lifetime.Max / math.max(pe.TimeScale, 0.05))
		elseif d:IsA("Beam") or d:IsA("Trail") then
			local fx = d :: Beam | Trail
			local delay = num(fx, "EmitDelay", 0)
			local duration = num(fx, "EmitDuration", 0)
			if fx:GetAttribute("EmitDelay") ~= nil then
				fx.Enabled = false
				task.delay(delay, function()
					fx.Enabled = true
					if duration > 0 then
						task.delay(duration, function()
							fx.Enabled = false
						end)
					end
				end)
				longest = math.max(longest, delay + duration)
			end
		end
	end
	return longest
end

-- Plays a template by name (e.g. "VFX_014") at a CFrame. Returns the clone.
function VFXPlayer.Play(name: string, at: CFrame, opts: PlayOptions?): Instance?
	local template = find(name)
	if not template or not template:IsA("BasePart") then
		warn(`[VFXPlayer] no template named {name}`)
		return nil
	end
	local o: PlayOptions = opts or {}
	local fx = template:Clone() :: BasePart
	fx.Transparency = 1
	fx.CanCollide = false
	fx.CanQuery = false
	fx.CanTouch = false
	fx.CastShadow = false
	-- Some templates hold nested Parts that aren't welded to the root, so move every part
	-- by the same offset, or the nested ones stay behind at the template's original spot.
	local origin = (template :: BasePart).CFrame
	for _, d in fx:GetDescendants() do
		if d:IsA("BasePart") then
			d.CFrame = at * origin:ToObjectSpace(d.CFrame)
			d.Transparency = 1
			d.CanCollide = false
			d.CanQuery = false
			d.CanTouch = false
		end
	end
	fx.CFrame = at

	local parts: { BasePart } = { fx }
	for _, d in fx:GetDescendants() do
		if d:IsA("BasePart") then
			table.insert(parts, d)
		end
	end
	for _, p in parts do
		if o.AttachTo then
			p.Anchored = false
			p.Massless = true
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = o.AttachTo
			weld.Part1 = p
			weld.Parent = p
		else
			p.Anchored = true
		end
	end

	fx.Parent = effectsFolder
	local lifetime = VFXPlayer.Emit(fx, o)
	Debris:AddItem(fx, o.Lifetime or (lifetime + 0.5))
	return fx
end

return VFXPlayer
