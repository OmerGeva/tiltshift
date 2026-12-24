// The first 50 rows are ranked by number of trees identified to species in
// the 63 US city inventories (see docs/render/trees.md). The renderer scales each
// artist-designed profile to the height from the tile.
//
// Use the greens in pigment() (3–7). A family or a height estimate
// alone cannot tell us where or when a tree is in bloom.
//
// Width as a percentage of height, crown lift, flare towards the top,
// rise of the outer boughs, pigment, lightness and foliage. The last field
// selects larger leaves (0), small clusters (1), pine sprays (2) or
// more steeply drooping evergreen branches (3).
const forms=[
  [ 92, 7, 9,4, 5, 8,1], //  1 London plane
  [ 88, 6,12,6, 5, 7,1], //  2 Crape myrtle
  [ 84, 5, 5,4, 6, 6,0], //  3 Norway maple
  [ 88, 8,13,5, 6, 8,1], //  4 Honey locust
  [ 56, 4, 4,6, 4, 7,0], //  5 Callery pear
  [ 76, 6,10,5, 5, 8,1], //  6 Green ash
  [ 72, 5, 7,3, 5, 6,0], //  7 Red maple
  [ 60, 3, 2,4, 4, 7,0], //  8 Sweetgum
  [ 72, 4, 5,2, 5, 6,1], //  9 Littleleaf linden
  [124, 7,11,2, 4, 5,0], // 10 Southern live oak
  [ 72, 4, 2,2, 4, 6,1], // 11 Pin oak
  [ 28,11, 7,4, 5, 8,0], // 12 Mexican fan palm
  [ 64, 2, 2,4, 3, 4,0], // 13 Southern magnolia
  [ 88, 7,15,6, 6, 8,1], // 14 Japanese zelkova
  [ 84, 6, 9,3, 5, 8,1], // 15 Common hackberry
  [ 76, 5, 7,4, 5, 7,0], // 16 Sugar maple
  [ 84, 6, 8,3, 3, 8,0], // 17 Silver maple
  [ 64, 4,14,7, 6, 7,0], // 18 Ginkgo
  [ 88, 7, 8,4, 6, 7,1], // 19 Chinese pistache
  [ 96, 9,15,6, 5, 7,1], // 20 American elm
  [100, 7,10,2, 6, 6,1], // 21 Chinese elm
  [ 76, 6,12,5, 5, 9,1], // 22 White ash
  [ 92, 6, 8,3, 4, 5,0], // 23 Northern red oak
  [ 64, 4, 6,5, 6, 6,0], // 24 American basswood
  [ 80, 6, 7,4, 3, 4,1], // 25 Purple-leaf plum
  [ 92, 7, 5,4, 5, 6,0], // 26 Camphor tree
  [108, 6, 9,2, 3, 5,1], // 27 Indian laurel fig
  [ 68, 5, 3,5, 6, 6,0], // 28 Freeman maple
  [ 48, 7, 6,3, 7, 9,0], // 29 Queen palm
  [ 92, 6, 8,4, 4, 6,1], // 30 Carrotwood
  [100, 6,12,6, 6, 8,1], // 31 Eastern redbud
  [ 92, 6,13,5, 6, 9,1], // 32 Siberian elm
  [ 88, 8,10,4, 6, 6,1], // 33 Arizona ash
  [ 24, 4,15,4, 3, 5,2], // 34 Italian cypress
  [ 60,10,13,2, 4, 7,2], // 35 Canary Island pine
  [ 96, 6, 9,4, 6, 7,0], // 36 Swamp white oak
  [108, 8,13,4, 4, 7,1], // 37 Jacaranda
  [ 80, 6, 8,4, 6, 7,1], // 38 Willow oak
  [ 96, 8,11,3, 5, 6,1], // 39 Japanese pagoda tree
  [ 64, 6, 5,5, 3, 6,0], // 40 Brisbane box
  [ 80, 5, 7,3, 5, 7,1], // 41 Evergreen pear
  [ 52, 5, 5,4, 6, 9,2], // 42 Bald cypress
  [ 76, 6,10,6, 4, 9,1], // 43 Japanese tree lilac
  [116, 7, 9,2, 4, 5,0], // 44 Coast live oak
  [ 52, 3, 8,4, 3, 6,2], // 45 Colorado blue spruce
  [ 56, 6, 5,5, 5, 8,0], // 46 Tuliptree
  [ 96, 7,10,5, 6, 6,1], // 47 California sycamore
  [104, 6, 9,3, 6, 6,0], // 48 Bur oak
  [ 64, 5, 6,3, 3, 7,0], // 49 Canary Island date palm
  [ 72, 6, 8,3, 4, 7,1], // 50 Victorian box
  [100, 7, 9,3, 4, 7,1], // 51 Flowering cherry
  [104, 6, 6,0, 6, 8,1], // 52 Weeping willow
  [ 36, 3, 8,4, 6, 9,0], // 53 Columnar poplar
  [ 80, 6,11,5, 5,10,1], // 54 Flowering dogwood
  // Regional additions. The profile numbers below are not survey ranks.
  [ 60, 5, 8,6, 4, 5,2], // 55 Eastern white pine
  [ 64,11,14,7, 5, 5,2], // 56 Pitch pine
  [ 56, 9,11,7, 5, 6,2], // 57 Virginia pine
  [ 48,10, 8,6, 4, 4,2], // 58 Shortleaf pine
  [ 56, 2, 7,2, 4, 5,3], // 59 Norway spruce
  [ 48, 2, 5,3, 3, 7,3], // 60 White spruce
  [ 52, 3, 6,1, 3, 4,3], // 61 Eastern hemlock
  [ 36, 3,11,3, 4, 5,3], // 62 Eastern redcedar
  [ 32, 4, 9,4, 3, 6,3], // 63 Atlantic white cedar
  [104, 6,11,3, 5, 6,0], // 64 White oak
  [ 88, 6, 7,4, 4, 6,0], // 65 Black oak
  [ 92, 3, 8,2, 6, 6,1], // 66 American beech
  [ 64, 4, 3,3, 4, 6,1], // 67 Black gum
];

// Use the exact integer range of the existing fourth float. One table
// lookup at tile upload. The sign distinguishes conifers in the shared
// shadow and distant meshes. Both signs have 24 bits of precision.
export const profiles=[0,...forms.map(([width,lift,flare,rise,hue,value,brush])=>
  (brush<2?1:-1)*(((width-12)/4)|(lift<<5)|(flare<<9)|(rise<<13)|
    (hue<<16)|((value-4)<<20)|((brush&1)<<23)))];

// The city files store broad families (compiler/planting.py). Bias the
// choices towards common local plantings. The first two lists are short
// and tall trees without a family, followed by oak/plane, elm/locust,
// upright, flowering, ginkgo, willow, conifer and palm. Numbers index profiles.
const east=[
  [3,3,6,7,8,9,9,15,16,17,22,24,28,39,43], [3,3,6,7,8,9,9,15,16,17,22,24,28,39,46],
  [1,1,1,11,11,23,36,38,48], [4,4,4,14,14,20,21,32], [5,5,5,5,53],
  [25,31,51,51,54,54], [18], [52], [42,45,55,55,59,59,60,61,62], [12,29,49]
];
const boston=[
  [3,6,7,7,9,16,22,24,43], [3,7,7,9,16,16,17,22,24,46],
  [1,11,23,23,36,48], [4,14,20,20,32],east[4],east[5],east[6],east[7],[45,55,55,59,60,61,62],east[9]
];
const dc=[
  [2,2,3,7,7,8,9,13,15,16,43], [3,7,7,8,9,13,15,16,46],
  [1,11,11,23,36,38,38], [4,14,14,20,20,21],east[4],
  [25,31,31,51,51,51,54],east[6],east[7],[42,42,45,55,57,58,62],east[9]
];
const west=[
  [2,7,8,13,13,19,26,27,27,30,37,40,40,50,50], [7,8,13,13,26,27,27,30,40,40,50],
  [1,1,1,44,47], [4,14,20,21,21,32], [5,5,41,53],
  [25,25,25,31,51,54],east[6],east[7],[34,35,35],east[9]
];
const south=[
  [2,2,2,7,13,15,19,33], [7,8,13,15,19,33,39],
  [1,10,10,10,23,38,48], [4,14,20,20,21,32],east[4],
  [25,31,31,54],east[6],east[7],[34,42,42,42],east[9]
];

// Hudson County uses USGS crown peaks with height but no species.
// Stay west of the Hudson and clear of the islands and Staten Island.
// Coordinates are metres in the New York tile set. Use the same test
// on the two detailed levels, regardless of how a tile is subdivided.
function hudson(x:number,y:number) {
  return y>=-9216&&y<3584&&x<.36*y-2200&&(y>=-4096||x<=-4800);
}
const jersey=[
  [3,7,7,8,9,11,16,17,23,31,54,64,66,67],
  [1,7,7,8,11,16,17,23,23,36,46,64,64,65,66,67]
];
const evergreens=[45,55,55,55,56,57,58,59,59,59,60,61,62,62,63,55];

// Run once as a decoded tile becomes a batch, before the WebGPU upload or
// WebGL culling. The original turn, surveyed height and ground stay intact.
export function prepareTrees(instances:Float32Array[],city:string,landmark?:string,level=0) {
  const mix=city==='san-francisco'?west:city==='austin'?south:
    city==='washington-dc'?dc:city==='boston'?boston:east;
  // Two landmark recipes explicitly name the species lining their paths.
  const plane=city==='new-york'&&landmark==='bryant-park';
  const elm=city==='washington-dc'&&landmark==='national-mall';
  const regional=city==='new-york'&&level>=2&&!landmark&&!instances[1].length;
  for(let kind=2;kind>=0;kind--){
    const list=instances[kind];
    let split=0;
    for(let i=0;i<list.length;i+=7){
      const key=list[i+3],form=key>>>8;
      const family=kind?kind+7:form>0&&form<=6?form+1:+(list[i+2]>9);
      const local=regional&&kind===0&&form===0&&hudson(list[i],list[i+1]);
      const evergreen=local&&(key&7)===0;
      const choices=evergreen?evergreens:local?jersey[family]:mix[family];
      const slot=(((key*149+53)&255)*choices.length)>>>8;
      const rank=plane&&family===2?1:elm&&family===3?20:choices[slot];
      list[i+3]=profiles[rank];
      // Partition the unlabelled survey in place. Move one in eight
      // into the existing, empty conifer group after it was processed.
      if(evergreen){
        for(let j=i;j<i+7;j++){
          const t=list[j];list[j]=list[split];list[split++]=t;
        }
      }
    }
    if(split){
      instances[1]=list.subarray(0,split);
      instances[0]=list.subarray(split);
    }
  }
}
