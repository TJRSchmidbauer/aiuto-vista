// Aiuto-Vista CYD enclosure v0.2 (parametric, OpenSCAD 2021.01 or newer)
// Part of the Aiuto-Vista fork of ScopeBuddy, see ../../LICENSE.md. Units: mm.
// World axes: x = width (left -> right as seen by the user), y = depth (front -> back), z = up.
//
// Parts (all printed open side up, no supports):
//   body   rounded shell, open at the front and at the back, two clips on top hold the stylus
//   plate  front plate with the display window and the 4 PCB posts (screw the CYD to it on the table)
//   lid    rear lid, carries the MT3608 boost module
//   hatch  battery hatch in the floor, carries the 18650 holder (take the cell out for charging)
//   pen    stylus for the resistive touch
//   openscad -D 'part="body"' -o body.stl aiuto-vista-cyd.scad
//   part = "body" | "plate" | "lid" | "hatch" | "pen" | "assembly"   (*_world: assembled position, for the viewer)
//   *_world exports the parts in their assembled position (for the viewer), without _world they lie flat for printing.

part    = "assembly";

// ---------- main dimensions ----------
a     = 30;      // display tilt from vertical (deg)
D     = 80;      // depth of the foot
Hv    = 60;      // total height
top_d = 26;      // depth of the flat top
tw    = 2.4;     // wall thickness
r     = 8;       // outer edge radius
Wi    = 104;     // inner width
Wo    = Wi + 2*tw;

// ---------- CYD 2.8" (measured) ----------
pcb_w = 85.8; pcb_h = 51.6;      // PCB (landscape: 85.8 wide, 51.6 high)
hole_dx = 78.5; hole_dy = 42;    // mounting hole centres (outer-to-outer 81.5 / 45 minus 3 mm)
stack_h = 4.4;                   // glass front -> PCB front face
win_w   = 64;  win_h = 46;       // visible window incl. grey touch border
win_dx  = 1.5; win_dy = 0;       // window centre vs. PCB centre: glass sits ~1.5 mm away from the USB edge
usb_left = false;                // USB edge of the CYD: false = right (technical side: USB, charging, switch), true = left
usbc_v  = 4.4;                   // USB-C centre is this far from the PCB centre along the USB edge (up if USB is on the left, down if on the right)
// the pen holder sits on the side opposite to the USB edge, the BNC sockets are always on the left

// ---------- parts ----------
bnc_d  = 10.0;                   // panel BNC thread hole
bnc_y  = [36, 60];  bnc_z = 16;  // left wall
dac_hole = 12.1; dac_len = 15; dac_w = 16.6;     // MCP4725 breakout: mounting hole spacing, length, width
sw_y   = 68; sw_z = 14;          // slide switch, right wall, lever points outward
sw_ear = 14.5; sw_pin = 1.9; sw_knob = 3.0; sw_travel = 3.1;
mt_w = 36; mt_h = 17;            // MT3608 boost module
mod_t = 40;                      // the MT3608 sits on the lid at this height along the lid
pen_d = 6.0; pen_clear = 0.4; pen_len = 70;
pen_yc = 47.6;                   // stylus lies along x on top, at this depth
// battery hatch (18650 holder 80 x 21 x 19, lies along x)
hat_x0 = 16; hat_x1 = 104; hat_y0 = 30; hat_y1 = 67;   // rebate in the floor (outline of the hatch)
opn_x0 = 20; opn_x1 = 100; opn_y0 = 39; opn_y1 = 58;   // opening, closed by the plug of the hatch
hat_sy = [34.2, 62.8];  hat_sx = 60;                    // screw positions of the hatch
pilot = 2.5; clear = 3.4;        // self-tapping screw: pilot / clearance
usb_slot_w = 13; usb_slot_h = 7.5;   // stadium-shaped plug opening (USB-C overmould)

// ---------- derived ----------
c = cos(a); s = sin(a);
yF = Hv*tan(a);  yR = yF + top_d;
L  = Hv/c;
cu = Wo/2;
tp = tw;                                   // front plate thickness
cv = L - 2.77 - 0.4 - pcb_h/2;             // PCB centre along the slope
r2 = r - tw;  sf = 28;

function unit(v) = v/norm(v);
function lint(p,d,q,e) = p + d*(((q[0]-p[0])*e[1]-(q[1]-p[1])*e[0])/(d[0]*e[1]-d[1]*e[0]));
function ins(A,B,t) = let(d=unit(B-A)) [A + [-d[1],d[0]]*t, d];   // line offset by t to the left (= inside)

P0=[0,0]; P1=[D,0]; P2=[yR,Hv]; P3=[yF,Hv];       // CCW outer profile (y,z)
bt_r = ins(P0,P1,r);  tp_r = ins(P2,P3,r);
fr_0 = ins(P3,P0,0);  rr_0 = ins(P1,P2,0);
VA = lint(bt_r[0],bt_r[1],fr_0[0],fr_0[1]);   // sphere centres on the front / rear planes
VE = lint(tp_r[0],tp_r[1],fr_0[0],fr_0[1]);
VB = lint(bt_r[0],bt_r[1],rr_0[0],rr_0[1]);
VC = lint(tp_r[0],tp_r[1],rr_0[0],rr_0[1]);
// rear plane at the floor / ceiling of the cavity (lid frame origin)
Q1 = lint(ins(P0,P1,tw)[0],ins(P0,P1,tw)[1],rr_0[0],rr_0[1]);
Q2 = lint(ins(P2,P3,tw)[0],ins(P2,P3,tw)[1],rr_0[0],rr_0[1]);
rd = unit(Q2-Q1);  rlen = norm(Q2-Q1);
post_x = [tw+3.8, Wo-tw-3.8];  post_t = [9, rlen-9];

module prof(pts,x0,w){ translate([x0,0,0]) rotate([90,0,90]) linear_extrude(w) polygon(pts); }
// front-plane frame (u along x, v up the slope, n outward normal; interior is n<0)
module F(u=0,v=0,n=0){ multmatrix([[1,0,0,u],[0,s,-c,v*s-n*c],[0,c,s,v*c+n*s],[0,0,0,1]]) children(); }
// rear-plane frame (x, t up the rear plane, k = depth into the part)
module R(x=0,t=0,k=0){ multmatrix([[1,0,0,x],[0,rd[0],-rd[1],Q1[0]+t*rd[0]-k*rd[1]],[0,rd[1],rd[0],Q1[1]+t*rd[1]+k*rd[0]],[0,0,0,1]]) children(); }
module sph(p,x,rad){ translate([x,p[0],p[1]]) sphere(r=rad,$fn=sf); }
module xcyl(y,z,d,x0,len){ translate([x0,y,z]) rotate([0,90,0]) cylinder(d=d,h=len,$fn=48); }
module stadium_x(len,w,h){ // along local x, long axis along local y
  hull(){ for(k=[-1,1]) translate([0,k*(w-h)/2,0]) rotate([0,90,0]) cylinder(d=h,h=len,$fn=32); } }

// ---------- rounded shell ----------
module between_planes(){
  zlo=-20; zhi=Hv+20;
  prof([[zlo*tan(a),zlo],[D+(yR-D)*zlo/Hv,zlo],[D+(yR-D)*zhi/Hv,zhi],[zhi*tan(a),zhi]],-1,Wo+2);
}
module outer(){
  intersection(){
    hull() for(x=[r,Wo-r], p=[VA,VB,VC,VE]) sph(p,x,r);
    between_planes();
  }
}
module cavity(){
  hull() for(x=[r,Wo-r]){
    for(p=[VA,VE]) hull(){ sph(p,x,r2); sph(p+[-8,0],x,r2); }
    for(p=[VB,VC]) hull(){ sph(p,x,r2); sph(p+[ 8,0],x,r2); }
  }
}
module inner_hull(rad){ hull() for(x=[r,Wo-r], p=[VA,VB,VC,VE]) sph(p,x,rad); }

// ---------- stylus clips on top ----------
module pen_clip(xc){
  zc = Hv + pen_d/2 + pen_clear/2;
  translate([xc-5,0,0]) rotate([90,0,90]) linear_extrude(10) difference(){
    union(){ translate([pen_yc,zc]) circle(d=pen_d+pen_clear+3.2,$fn=48);
             translate([pen_yc-4.8,Hv-0.6]) square([9.6,zc-Hv+0.6]); }
    translate([pen_yc,zc]) circle(d=pen_d+pen_clear,$fn=48);
    translate([pen_yc-2.6,zc]) square([5.2,10]);          // snap opening, narrower than the pen
  }
}

// ---------- MCP4725 mounting (on the floor, under each BNC socket) ----------
module dac_posts(){ for(y=bnc_y) for(k=[-1,1]) translate([8.5,y+k*dac_hole/2,tw-0.01]) difference(){
    cylinder(d=5.6,h=3.6,$fn=24); translate([0,0,0.4]) cylinder(d=2.2,h=4,$fn=20); } }
module dac_ghost(){ for(y=bnc_y) translate([8.5-2.5,y-dac_w/2,tw+3.6]) color("red") cube([dac_len,dac_w,1.6]); }

// ---------- body ----------
module body_w(){
  difference(){
    union(){
      difference(){ outer(); cavity(); }
      // lid posts, merged into the side walls
      for(x=post_x, t=post_t) R(x,t,tw) cylinder(d=8.5,h=10,$fn=32);
      // plate screws: pillars are on the plate, the body only gets holes
      for(k=[-1,1]) translate([Wo-tw+0.2,sw_y,sw_z+k*sw_ear/2]) rotate([0,-90,0]) cylinder(d=sw_pin,h=2.6,$fn=24);
      for(k=[-1,1]) pen_clip(cu+k*26);
      for(y=hat_sy) translate([hat_sx,y,tw-0.01]) cylinder(d=6.4,h=5.5,$fn=28);   // hatch screw posts
      dac_posts();
    }
    for(x=post_x, t=post_t) R(x,t,tw+2) cylinder(d=pilot,h=9,$fn=24);          // lid pilot holes
    for(y=bnc_y) xcyl(y,bnc_z,bnc_d,-1,tw+2);                                   // BNC holes
    translate([Wo-tw-1, sw_y-(sw_knob+0.4)/2, sw_z-(sw_travel+sw_knob+0.6)/2]) cube([tw+2,sw_knob+0.4,sw_travel+sw_knob+0.6]);   // switch slot
    // CYD USB-C plug opening (USB edge on the left)
    F(usb_left?-1:Wo-tw-1, cv+(usb_left?usbc_v:-usbc_v), -tp-stack_h-1.6-1.6) stadium_x(tw+2, usb_slot_w, usb_slot_h);
    // battery hatch: opening + rebate from below, pilot holes for the hatch screws
    translate([opn_x0,opn_y0,-1]) cube([opn_x1-opn_x0,opn_y1-opn_y0,tw+2]);
    translate([hat_x0,hat_y0,-1]) cube([hat_x1-hat_x0,hat_y1-hat_y0,1+1.2]);
    for(y=hat_sy) translate([hat_sx,y,1.1]) cylinder(d=pilot,h=7,$fn=20);
    for(x=[14,Wo-14], y=[12,72]) translate([x,y,-0.01]) cylinder(d=9.2,h=1.2,$fn=32);   // silicone feet
    for(x=plate_sx) { translate([x,9,-1]) cylinder(d=clear,h=tw+2,$fn=24);              // plate screws from below
                      translate([x,37.6,Hv-tw-1]) cylinder(d=clear,h=tw+2.2,$fn=24); } // plate screws from above
  }
}
plate_sx = [5.8, Wo-5.8];    // x of the plate screws (in the free margin beside the PCB)

module body(){ body_w(); }

// ---------- front plate ----------
module plate_raw(){
  difference(){
    union(){
      intersection(){
        inner_hull(r2-0.15);
        F(-1,-20,-tp) cube([Wo+2,L+40,tp]);
      }
      // PCB posts
      for(sx=[-1,1], sy=[-1,1]) F(cu+sx*hole_dx/2, cv+sy*hole_dy/2, -tp)
        translate([0,0,-stack_h]) cylinder(d=6,h=stack_h+0.3,$fn=32);
      // pillars for the 4 screws (world aligned: bottom screws from below, top screws from above)
      for(x=plate_sx){
        translate([x-3.2,5.8,tw+0.1]) cube([6.4,6.4,6.5]);          // column down to the floor
        translate([x-3.2,33.6,Hv-tw-8.1]) cube([6.4,8,8]);          // column up to the top wall
      }
    }
    for(sx=[-1,1], sy=[-1,1]) F(cu+sx*hole_dx/2, cv+sy*hole_dy/2, -tp-stack_h-0.01) cylinder(d=pilot,h=stack_h+0.8,$fn=24);
    F(cu+win_dx*(usb_left?1:-1), cv+win_dy, 0) translate([-win_w/2,-win_h/2,-tp-1]) cube([win_w,win_h,tp+2]);
    for(x=plate_sx){ translate([x,9,tw]) cylinder(d=pilot,h=6,$fn=20); translate([x,37.6,Hv-tw-7]) cylinder(d=pilot,h=7.1,$fn=20); }
  }
}

// ---------- lid ----------
module module_pocket(x0,t0,w,h){ // 4 short bars around a flat module, on the lid inner face
  bar=1.2; hh=3; ln=0.55;
  // L-shaped corner brackets, the two legs overlap in the corner so the union stays manifold
  for(cx=[0,1], cy=[0,1]){
    xs = cx ? x0+w-w*ln : x0-bar;   ys = cy ? t0+h : t0-bar;
    translate([xs,ys,tw-0.01]) cube([w*ln+bar,bar,hh]);
    xv = cx ? x0+w : x0-bar;        yv = cy ? t0+h-h*ln : t0-bar;
    translate([xv,yv,tw-0.01]) cube([bar,h*ln+bar,hh]);
  }
}
module lid_w(){
  difference(){
    union(){
      intersection(){ inner_hull(r2-0.15); R(-1,-20,0) cube([Wo+2,rlen+40,tw]); }
      R(0,0,0) module_pocket(cu-mt_w/2, mod_t-mt_h/2, mt_w, mt_h);
    }
    for(x=post_x, t=post_t) R(x,t,-1) cylinder(d=clear,h=tw+2,$fn=24);
  }
}

// ---------- battery hatch (floor) ----------
module hatch(){
  difference(){
    union(){
      translate([hat_x0+0.2,hat_y0+0.2,0]) cube([hat_x1-hat_x0-0.4,hat_y1-hat_y0-0.4,1.2]);
      translate([opn_x0+0.2,opn_y0+0.2,1.1]) cube([opn_x1-opn_x0-0.4,opn_y1-opn_y0-0.4,tw-1.1]);
    }
    for(y=hat_sy) translate([hat_sx,y,-1]) cylinder(d=clear,h=3,$fn=24);
    for(x=[40,80], y=[opn_y0+2.2,opn_y1-2.2]) translate([x-1.6,y-0.8,-1]) cube([3.2,1.6,tw+2]);   // zip tie slots for the holder
  }
}

// ---------- stylus ----------
module pen_part(){
  difference(){
    union(){
      hull(){ translate([0,0,0.8]) sphere(r=0.8,$fn=24); translate([0,0,14]) cylinder(r=pen_d/2,h=0.01,$fn=48); }
      translate([0,0,14]) cylinder(r=pen_d/2,h=pen_len-14-3,$fn=48);
      hull(){ translate([0,0,pen_len-3]) cylinder(r=pen_d/2,h=0.01,$fn=48); translate([0,0,pen_len-1.8]) sphere(r=1.8,$fn=24); }
    }
  }
}

module plate_w(){ difference(){ plate_raw(); body(); } }   // pillars never intrude into the shell
// ---------- outputs ----------
// flat, print-ready orientations: body in world coordinates (front face down is done in the slicer),
// plate and lid with the visible face on the bed.
module plate_print(){ rotate([180,0,0]) translate([0,0,0]) F_inv() plate_w(); }
module F_inv(){ multmatrix([[1,0,0,0],[0,s,c,0],[0,-c,s,0],[0,0,0,1]]) children(); }   // world -> front frame (v,n up)
module lid_print(){ R_inv() lid_w(); }
module R_inv(){ // world -> rear frame
  multmatrix([[1,0,0,0],[0,rd[0],rd[1],0],[0,-rd[1],rd[0],0],[0,0,0,1]]) translate([0,-Q1[0],-Q1[1]]) children(); }

if(part=="body" || part=="body_world") body();
else if(part=="plate_world") plate_w();
else if(part=="lid_world") lid_w();
else if(part=="plate") plate_print();
else if(part=="lid") lid_print();
else if(part=="hatch") hatch();
else if(part=="pen") pen_part();
else if(part=="assembly") { body(); color("orange") plate_w(); color("gold") lid_w(); color("white") hatch(); }
