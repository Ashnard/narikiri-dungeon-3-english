-- Read-only team position trace for the altar and boss routes.
local function word(p)
  local v=0
  for i=3,0,-1 do v=v*256+emu.read(p+i,emu.memType.gbaMemory) end
  return v
end
local last=-1
L.on_exec(0x080004ec,0x080004ec,function()
  if L.frame==last or L.frame%10~=0 then return end
  last=L.frame
  local base=word(0x0200337c)
  if base<0x02000000 or base>=0x02040000 then return end
  local row={tostring(L.frame)}
  for i=0,4 do
    local p=base+0x4c+72*i
    row[#row+1]=string.format("%d,%d",word(p+12)//256,word(p+16)//256)
  end
  L.log(table.concat(row," "))
end)
