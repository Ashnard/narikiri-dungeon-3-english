-- Plays the first mission from the end of the route given to emu.py.
-- Waits for the field cursor before each order, so battles may take any time.
-- Writes its own inputs to bot.route, which replays without this script.
-- WALK={{team,x,y},...} plays another mission: tile centres to walk to in order.
-- {team,item=row,member=n} uses an item instead. Rows and members count from 0.
local M=emu.memType.gbaMemory
local function u16(p) return emu.read(p,M)|emu.read(p+1,M)<<8 end
local function u32(p) return u16(p)|u16(p+2)<<16 end
local function field()
  local b=u32(0x0200337c)
  return b>=0x02000000 and b<0x02040000 and b or nil
end
local function team(i)
  local b=field(); if not b then return end
  local p=b+0x4c+72*i
  return u32(p+12)//16,u32(p+16)//16
end
local function cursor() local b=field(); if b then return u16(b+16),u16(b+18) end end
-- Object 0: tile 0 is the field cursor, tile 0x14 the hand of an open menu.
local function object()
  local a,b,c=u16(0x07000000),u16(0x07000002),u16(0x07000004)
  if a&0x0300==0x0200 or a&0xff>=160 or b>>14~=1 or c>>12~=6 then return end
  return c&0x3ff
end
local function idle() return field() and object()==0 end

local rows={}
local function press(spec,n)
  L.press(spec,n)
  local last=rows[#rows]
  if last and last[1]==spec then last[2]=last[2]+n else rows[#rows+1]={spec,n} end
  while not L.route_done() do coroutine.yield() end
end
local function tap(k,wait) press(k,5); press("-",wait) end

local finished,turn=false,0
-- Advance battles and dialogue until the field cursor has been steady.
local function ready()
  local calm,gap,taps=0,0,0
  while calm<60 do
    if finished then return false end
    if idle() then calm,gap=calm+1,0; press("-",1)
    else
      calm,gap=0,gap+1
      if object()==0x14 and field() then tap("b",30)
      elseif gap>=16 then
        -- B closes the enemy data window, which ignores A.
        gap,taps=0,taps+1; press(taps%12==0 and "b" or "a",4)
      else press("-",1) end
    end
  end
  return true
end

local function axis(value,goal,less,more)
  local d=goal-value
  if math.abs(d)<2 then return false end
  press(d<0 and less or more,math.max(1,math.min(60,math.abs(d)//2))); press("-",10)
  return true
end
local function point(x,y)
  for _=1,14 do
    local cx,cy=cursor(); if not cx then return end
    if not axis(cx,x,"left","right") and not axis(cy,y,"up","down") then return end
  end
end
local function near(ax,ay,bx,by,r) return math.abs(ax-bx)<=r and math.abs(ay-by)<=r end

-- One order and the end of the turn. A battle or scene may cut in at any
-- point and take the cursor away. The caller then waits and tries again.
local function order(i,x,y,tx,ty)
  for _=1,6 do
    local cx,cy=cursor(); if not cx then return end
    if near(cx,cy,x,y,3) then break end
    tap("l",75)
  end
  if not idle() then return end
  tap("a",50); tap("a",50); point(tx,ty)
  if not field() then return end
  tap("a",65)
  if object()==0x14 then tap("b",50) end
  if not idle() then return end
  tap("b",60)
  if object()~=0x14 then return end
  turn=turn+1
  L.shot(string.format("turn%02d.png",turn))
  L.log(string.format("order %d: team %d %d,%d -> %d,%d at frame %d",turn,i,x,y,tx,ty,L.frame))
  tap("a",200)
end

local function move(i,tx,ty)
  tx,ty=math.floor(tx*16),math.floor(ty*16)
  local lx,ly
  for _=1,12 do
    if not ready() then return false end
    local x,y=team(i)
    if x==0 then L.log("team "..i.." is out"); return true end
    if near(x,y,tx,ty,4) then return true end
    -- The game can refuse a spot next to a wall or a team. Aim a little shorter.
    if x==lx and y==ly then
      if math.abs(tx-x)>8 then tx=tx+(tx>x and -6 or 6) end
      if math.abs(ty-y)>8 then ty=ty+(ty>y and -6 or 6) end
    end
    lx,ly=x,y
    order(i,x,y,tx,ty)
  end
  L.log("team "..i.." could not get there")
  return true
end

-- Use the item in this row of the Items tab on a team member, then end the turn.
local function item(i,row,member)
  if not ready() then return false end
  for _=1,6 do
    local x,y=team(i); local cx,cy=cursor(); if not cx then return true end
    if near(cx,cy,x,y,3) then break end
    tap("l",75)
  end
  tap("a",60); tap("down",30); tap("down",30); tap("a",120)
  tap("down",30); tap("down",60); tap("a",60)
  for _=1,row do tap("down",30) end
  tap("a",90)
  for _=1,member do tap("right",30) end
  L.shot("item"..L.frame..".png"); tap("a",60); L.shot("item"..L.frame..".png"); press("-",60)
  L.log(string.format("item %d: team %d member %d at frame %d",row,i,member,L.frame))
  for _=1,8 do if idle() then break end tap("b",60) end
  if idle() then tap("b",60); if object()==0x14 then tap("a",200) end end
  return true
end

-- Do not stop on tile (15,18). Its locked door message cancels the next order.
-- Expects Caro in the Scholar costume and Lloyd at (80,338). See tools/chapter_run.py.
-- Lloyd clears the way, Caro opens the altar, then Lloyd, Stahn and Reid face Elrane.
local PLAN=WALK or {
  {0,15.9,27},{0,12.6,26},{0,2.5,26.5},{3,8.5,19.5},{3,18.5,19.5},{3,22.6,19.5},
  {3,23,13.5},{3,21.5,11.6},{0,3.6,19.5},{0,12.9,19},{0,20.6,17.1},{3,23,16.4},
  {0,20.6,13.1},{0,20.6,11.6},{0,21.1,10},{0,21.1,9.5},{3,20.5,11.2},{3,20.5,6.8},
  {3,20.5,4.8},{1,2.9,25.5},{1,3.9,21.2},{1,5.9,18.5},{1,10.7,18.5},{1,14.1,18.5},
  {1,17.6,18.5},{1,20.5,18.5},{1,20.5,14},{1,20.5,10},{1,20.5,6},{1,20.5,4.8},
  -- Elrane keeps the damage from earlier fights, so Reid can finish what Stahn began.
  {2,2.9,25.5},{2,3.9,21.2},{2,5.9,18.5},{2,10.7,18.5},{2,14.1,18.5},{2,17.6,18.5},
  {2,20.5,18.5},{2,20.5,14},{2,20.5,10},{2,20.5,6},{2,20.5,4.8},{0,20.5,6.8},{0,20.5,4.8}}
L.on_exec(0x080c7668,0x080c7668,function() if emu.getState()["cpu.r1"]==LAST_LINE then finished=true end end)

local function play()
  for n=FROM or 1,#PLAN do
    local s=PLAN[n]
    local go
    if s.item then go=item(s[1],s.item,s.member or 0) else go=move(s[1],s[2],s[3]) end
    if not go then break end
  end
  if not finished then ready() end
  if finished then press("-",150); tap("a",240) end
  L.log(finished and "reached the town" or "mission not finished")
end
local co
L.on_frame(function()
  if not co then
    if not L.route_done() then return end
    co=coroutine.create(play)
  end
  if coroutine.status(co)=="dead" then return end
  local ok,err=coroutine.resume(co)
  if not ok then L.log("error "..tostring(err)) end
  if coroutine.status(co)=="dead" then
    local t={}; for _,r in ipairs(rows) do t[#t+1]=r[2].." "..r[1] end
    L.write_file("bot.route",table.concat(t,"\n").."\n")
    L.stop()
  end
end)
