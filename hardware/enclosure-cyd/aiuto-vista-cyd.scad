// Aiuto-Vista CYD enclosure (parametric, OpenSCAD 2021.01 or newer)
// Part of the Aiuto-Vista fork of ScopeBuddy, see ../../LICENSE.md. Units: mm.
// World axes: x = width (left -> right as seen by the user), y = depth (front -> back), z = up.
//
//   openscad -D 'part="body"' -D 'battery="18650"' -o body-18650.stl aiuto-vista-cyd.scad
//   part    = "body" | "lid" | "assembly"
//   battery = "18650" (holder lies along x) | "lipo" (803040, 40x30x8)

part    = "assembly";
battery = "18650";

// ---------- main dimensions ----------
a     = 30;      // display tilt from vertical (deg)
D     = 80;      // depth of the foot
Hv    = 60;      // total height
top_d = 26;      // depth of the flat top
tw    = 2.4;     // wall thickness
Wi    = 104;     // inner width
Wo    = Wi + 2*tw;

// ---------- CYD 2.8" (measured by the user) ----------
pcb_h   = 50;                    // PCB height (86 wide)
hole_dx = 78.5; hole_dy = 42;    // mounting hole centres
stack_h = 4.4;                   // glass front -> PCB front face
win_w   = 64;  win_h = 46;       // visible window incl. grey touch border
win_dx  = 0;   win_dy = 0;       // window offset vs. PCB centre (verify on the real board)

// ---------- parts ----------
bnc_d  = 10.0;                   // panel BNC thread hole
bnc_y  = [34, 58];  bnc_z = 12;  // on the left wall
sw_y   = 66; sw_z = 14;          // slide switch on the right wall (lever points outward)
sw_ear = 14.5; sw_pin = 1.9;     // ear hole spacing, heat-stake pin diameter
sw_knob = 3.0; sw_travel = 3.1;
usb_y  = 52; usb_z = 9; usb_w = 10; usb_h = 4;   // charge socket opening, right wall (placeholder)
pen_d  = 6.0; pen_clear = 0.4;   // pen diameter, clearance
pilot  = 2.5; clear = 3.4;       // self-tapping screw: pilot / clearance

// ---------- derived ----------
c = cos(a); s = sin(a);
yF = Hv*tan(a);  yR = yF + top_d;
L  = Hv/c;                           // slope length of the front face
cu = Wo/2;
cv = L - 2.77 - 0.4 - pcb_h/2;       // PCB centre along the slope
pen_od = pen_d + pen_clear + 2*2.2;
pen_v0 = 12;  pen_v1 = L - 2;


function unit(v) = v/norm(v);
function lint(p,d,q,e) = p + d*(((q[0]-p[0])*e[1]-(q[1]-p[1])*e[0])/(d[0]*e[1]-d[1]*e[0]));
function insl(A,B) = let(d=unit(B-A)) [A + [-d[1],d[0]]*tw, d];   // line offset by tw to the left (= inside)

// CCW outer profile in (y,z)
P0=[0,0]; P1=[D,0]; P2=[yR,Hv]; P3=[yF,Hv];
bt = insl(P0,P1);  tp = insl(P2,P3);  fr = insl(P3,P0);
rear = [P1, unit(P2-P1)];
Q0 = lint(fr[0],fr[1],bt[0],bt[1]);
Q1 = lint(bt[0],bt[1],rear[0],rear[1]);
Q2 = lint(tp[0],tp[1],rear[0],rear[1]);
Q3 = lint(fr[0],fr[1],tp[0],tp[1]);
rd = unit(Q2-Q1);                     // direction up the rear plane (y,z)
rlen = norm(Q2-Q1);
post_x = [tw+3, Wo-tw-3];            // lid screw posts sit against the side walls
post_t = [8, rlen-8];

module prof(pts,x0,w){ translate([x0,0,0]) rotate([90,0,90]) linear_extrude(w) polygon(pts); }
// front-plane frame: u along x, v up the slope, n = outward normal (interior is n<0)
module F(u=0,v=0,n=0){ multmatrix([[1,0,0,u],[0,s,-c,v*s-n*c],[0,c,s,v*c+n*s],[0,0,0,1]]) children(); }
// rear-plane frame: x, t up the rear plane, k = depth into the part (k>0 inside)
module R(x=0,t=0,k=0){ multmatrix([[1,0,0,x],[0,rd[0],-rd[1],Q1[0]+t*rd[0]-k*rd[1]],[0,rd[1],rd[0],Q1[1]+t*rd[1]+k*rd[0]],[0,0,0,1]]) children(); }
module xcyl(y,z,d,x0,len){ translate([x0,y,z]) rotate([0,90,0]) cylinder(d=d,h=len,$fn=48); }

module outer(){ prof([P0,P1,P2,P3],0,Wo); }
module cavity(){ prof([Q0, Q1+bt[1]*3, Q2-tp[1]*3, Q3],tw,Wi); }   // rear corners pushed 3 mm past the rear plane = open rear

// ---------- pen holder (right side, front flush with the display face) ----------
module pen_outline(){ translate([Wo-1,0]) offset(r=2.6) offset(delta=-2.6) square([pen_od+1,pen_od]); }   // 2D: x=u, y=depth into the part
module pen_solid(){
  F(0,pen_v0,0) rotate([-90,0,0]) linear_extrude(pen_v1-pen_v0) pen_outline();
  difference(){   // eyelet tab for the securing band, hole along n
    F(Wo+pen_od-4, pen_v1-11, -5) cube([8,9,5]);
    F(Wo+pen_od+1, pen_v1-6.5, 0) translate([0,0,-8]) cylinder(d=4,h=10,$fn=32);
  }
}
module pen_bore(){ F(Wo-1+(pen_od+1)/2+0.5, pen_v0+2, -pen_od/2) rotate([-90,0,0]) cylinder(d=pen_d+pen_clear,h=pen_v1-pen_v0,$fn=48); }

// ---------- battery ribs ----------
module battery_ribs(){
  if(battery=="18650"){   // holder ~ 80 x 21 x 19
    bx0 = Wo-tw-82; by0 = 27; bd = 22.5;
    translate([bx0-1.6,by0,tw-0.01]) cube([1.6,bd,5]);
    translate([bx0+82,by0,tw-0.01]) cube([1.6,bd,5]);
    translate([bx0+10,by0-1.6,tw-0.01]) cube([62,1.6,3]);
    translate([bx0+10,by0+bd,tw-0.01]) cube([62,1.6,3]);
  } else {                // LiPo 803040: 40 x 30 x 8
    lx=30; ly=30;
    for(p=[[lx-1.6,ly-1.6],[lx+41.5,ly-1.6],[lx-1.6,ly+31.5],[lx+41.5,ly+31.5]]) translate([p[0],p[1],tw-0.01]) cube([2.1,2.1,6]);
  }
}

// ---------- body ----------
module body(){
  difference(){
    union(){
      difference(){ outer(); cavity(); }
      // PCB posts, hanging from the inside of the front plate
      for(sx=[-1,1], sy=[-1,1])
        F(cu+sx*hole_dx/2, 0+cv+sy*hole_dy/2, -tw)
          difference(){
            translate([0,0,-stack_h]) cylinder(d=6,h=stack_h+0.3,$fn=32);
            translate([0,0,-stack_h-0.01]) cylinder(d=pilot,h=stack_h+1,$fn=24);
          }
      // lid posts
      for(x=post_x, t=post_t) R(x,t,tw) cylinder(d=7,h=10,$fn=32);
      // heat-stake pins for the slide switch
      for(k=[-1,1]) translate([Wo-tw+0.2,sw_y,sw_z+k*sw_ear/2]) rotate([0,-90,0]) cylinder(d=sw_pin,h=2.6,$fn=24);
      battery_ribs();
      pen_solid();
    }
    // lid posts get their pilot holes after the union (so the pen/ribs cannot fill them)
    for(x=post_x, t=post_t) R(x,t,tw+2) cylinder(d=pilot,h=9,$fn=24);
    F(cu+win_dx, cv+win_dy, 0) translate([-win_w/2,-win_h/2,-tw-1]) cube([win_w,win_h,tw+2]);   // display window
    for(y=bnc_y) xcyl(y,bnc_z,bnc_d,-1,tw+2);                                                      // BNC holes
    translate([Wo-tw-1, sw_y-(sw_knob+0.4)/2, sw_z-(sw_travel+sw_knob+0.6)/2]) cube([tw+2,sw_knob+0.4,sw_travel+sw_knob+0.6]);  // switch slot
    translate([Wo-tw-1, usb_y-usb_w/2, usb_z-usb_h/2]) cube([tw+2,usb_w,usb_h]);                   // charge socket
    for(x=[12,Wo-12], y=[12,D-12]) translate([x,y,-0.01]) cylinder(d=10.2,h=1.2,$fn=32);            // silicone feet
    pen_bore();
  }
}

// ---------- lid ----------
module lid(){
  w = Wi-0.4; len = rlen-0.4;
  difference(){
    cube([w,len,tw]);
    for(x=[post_x[0]-tw-0.2, post_x[1]-tw-0.2], t=[post_t[0]-0.2, post_t[1]-0.2]) translate([x,t,-1]) cylinder(d=clear,h=tw+2,$fn=24);
  }
}

if(part=="body") body();
else if(part=="lid") lid();
else { body(); color("orange") R(tw+0.2,0.2,0) lid(); }
