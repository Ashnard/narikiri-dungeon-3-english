-- Page through the scenes chosen by tools/scenes.py and capture each full page.
local M=emu.memType.gbaMemory
local pages,start,tapped,shots,hurry={},0,false,0,20
L.on_exec(0x080c7668,0x080c7668,function()
  local p,t=emu.getState()["cpu.r1"],{}
  for i=0,511 do
    local c=emu.read(p+i,M); if c==0 then break end
    t[#t+1]=string.char(c)
  end
  t=table.concat(t)
  L.log(string.format("line %08x %s",p,(t:gsub("\n","|"))))
  pages={}
  for page in (t.."%k"):gmatch("(.-)%%k") do pages[#pages+1]=#page end
  start,tapped,hurry=L.frame,false,20
end)
-- The last instruction of the scene loop.
L.on_exec(0x080b0c08,0x080b0c08,function() L.log("scenes done"); L.stop() end)
-- The red arrow appears in the corner once the whole page has been drawn.
-- One buffer read is far faster than emu.getPixel for each point.
local function full()
  local b,w=emu.getScreenBuffer(),emu.getScreenSize().width
  for y=146,158,2 do for x=226,238,2 do
    local c=b[y*w+x+1]
    if (c>>16&0xff)>190 and (c>>8&0xff)<90 and (c&0xff)<150 then return true end
  end end
  return false
end
L.on_frame(function(n)
  local wait,length=n-start,pages[1]
  if not length then
    if wait>=40 then L.press("a",4); start=n end
  elseif not tapped and wait>=hurry then
    -- A finishes a page that is still being typed. It would skip one that is done.
    tapped=true; if length>=14 and not full() then L.press("a",4) end
  elseif wait>=30 and wait%4==0 and full() or wait>=90+5*length then
    shots=shots+1; L.shot(string.format("page%04d.png",shots))
    if not full() then L.log("no arrow on page "..shots) end
    table.remove(pages,1); L.press("a",4); start,tapped=n,false
    hurry=70 -- a page after a wait usually fills at once
  end
end)
