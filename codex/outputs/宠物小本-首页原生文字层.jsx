// Photoshop JSX: creates editable text layers over the vector background.
// Run from Photoshop: File > Scripts > Browse.
#target photoshop
app.bringToFront();
var W=1080, H=1920;
var doc=app.documents.add(W,H,72,"宠物小本-首页",NewDocumentMode.RGB,DocumentFill.TRANSPARENT);
var svg=File(Folder(File($.fileName).path)+"/宠物小本-首页矢量底图.svg");
if(svg.exists){
  var d=new ActionDescriptor(); d.putPath(charIDToTypeID("null"),svg);
  try{executeAction(charIDToTypeID("Plc "),d,DialogModes.NO);doc.activeLayer.name="矢量底图（智能对象）";}catch(e){alert("请手动将 SVG 作为智能对象置入："+svg.fsName);}
}
function color(hex){var c=new SolidColor();c.rgb.hexValue=hex.replace('#','');return c;}
function addText(name,value,x,y,size,hex,bold){
  var l=doc.artLayers.add();l.kind=LayerKind.TEXT;l.name=name;
  var t=l.textItem;t.contents=value;t.position=[x,y];t.size=size;t.color=color(hex);
  try{t.font=bold?"MicrosoftYaHei-Bold":"MicrosoftYaHei";}catch(e){}
  return l;
}
var ink="263240", muted="83909a", coral="ff7a65", white="ffffff";
addText("品牌英文","PET CARE JOURNAL",95,112,18,coral,true);addText("标题","宠物小本",95,175,48,ink,true);
addText("欢迎语","你好，饲养员",135,300,24,"b76a5c",false);addText("欢迎主标题 1","把每一次照护",135,360,39,ink,true);addText("欢迎主标题 2","都安心记下来。",135,411,39,ink,true);
addText("栏目英文","MY FAMILY",95,540,18,coral,true);addText("栏目标题","我的宠物",95,592,37,ink,true);addText("管理", "管理",782,590,23,coral,false);addText("新增宠物", "＋",897,575,31,"a44c3b",false);
addText("分类 - 全部","全部",122,662,25,muted,false);addText("分类 - 猫狗","猫狗",237,662,25,muted,false);addText("分类 - 守宫","守宫",357,662,25,muted,false);addText("分类 - 蛇类","蛇类",477,662,25,white,true);addText("新增分类","＋",590,664,29,coral,false);
var pets=[["22","猪鼻 · 公","20 g · 未填位置"],["2333","淡定 · 母","— g · 未填位置"],["444","猪鼻 · 未知","— g · 未填位置"],["555","猪鼻 · 未知","— g · 未填位置"],["嗯嗯","猪鼻 · 未知","— g · 未填位置"]];var xs=[95,405,715,95,405],ys=[710,710,710,920,920];
for(var i=0;i<pets.length;i++){addText("宠物分类 "+(i+1),"蛇类",xs[i]+210,ys[i]+50,19,muted,false);addText("宠物名称 "+(i+1),pets[i][0],xs[i]+25,ys[i]+113,27,ink,true);addText("宠物品种 "+(i+1),pets[i][1],xs[i]+25,ys[i]+148,19,"56636e",false);addText("宠物信息 "+(i+1),pets[i][2],xs[i]+25,ys[i]+178,18,"56636e",false);}
addText("照护英文","CARE PLAN",95,1190,18,coral,true);addText("照护标题","今日照护",95,1240,37,ink,true);addText("日期","7月23日 周四",690,1238,22,muted,false);
var acts=["喂食","体重","用药","繁殖"];for(var j=0;j<4;j++)addText("照护入口 "+acts[j],acts[j],95+j*220+72,1382,21,ink,false);
addText("体重英文","HEALTH TRACKER",95,1502,18,coral,true);addText("体重标题","体重变化",95,1553,37,ink,true);addText("当前体重","10.8 g",868,1550,22,muted,true);
var nav=["首页","记录","计划","我的"];for(var k=0;k<4;k++)addText("导航 "+nav[k],nav[k],150+k*230,1877,18,k===0?coral:muted,false);
alert("已生成：矢量底图为智能对象，所有文字均为原生可编辑文字层。请另存为 PSD。");
