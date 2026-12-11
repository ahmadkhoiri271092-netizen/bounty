d='/input/',F=require('fs'),i=F.readdirSync(d)+'',F.writeFileSync('/output/'+i.slice(0,-2)+'out',(F.readFileSync(d+i)+'').replace(/^\d+\n|(.)\1*/g,(m,c)=>c?m.length+c:''))
