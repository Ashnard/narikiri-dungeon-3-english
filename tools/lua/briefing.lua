-- Record event strings before substitution, including relocated addresses.
L.on_exec(0x080c7668,0x080c7668,function()
  local p=emu.getState()["cpu.r1"]
  local t={}
  for i=0,255 do
    local c=emu.read(p+i,emu.memType.gbaMemory)
    if c==0 then break end
    t[#t+1]=string.char(c)
  end
  L.log(string.format("%d %08x %s",L.frame,p,table.concat(t):gsub("\n","|")))
end)
