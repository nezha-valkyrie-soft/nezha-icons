import fs from 'node:fs';
const pkgs={core:'@nezhavalkyriesoft/nezha-icons',react:'@nezhavalkyriesoft/nezha-icons-react',vue:'@nezhavalkyriesoft/nezha-icons-vue',svelte:'@nezhavalkyriesoft/nezha-icons-svelte'};
for(const [dir,name] of Object.entries(pkgs)){
 const p=`packages/${dir}/package.json`;const j=JSON.parse(fs.readFileSync(p));
 Object.assign(j,{name,description:'NezhaIcons 3D realistic vector icons',keywords:['icons','3d','svg','nezha'],homepage:'https://github.com/nezha-valkyrie-soft/nezha-icons',repository:{type:'git',url:'git+https://github.com/nezha-valkyrie-soft/nezha-icons.git'},publishConfig:{access:'public'},files:['dist','src','README.md','LICENSE'],scripts:{build:'tsc -p tsconfig.json'},devDependencies:{typescript:'^5.7.0'}});
 if(dir==='core')j.files.push('icons.json');
 fs.writeFileSync(p,JSON.stringify(j,null,2)+'\n');
 fs.copyFileSync('README.md',`packages/${dir}/README.md`);fs.copyFileSync('LICENSE',`packages/${dir}/LICENSE`);
 fs.writeFileSync(`packages/${dir}/tsconfig.json`,JSON.stringify({compilerOptions:{target:'ES2022',module:'ESNext',moduleResolution:'bundler',declaration:true,outDir:'dist',rootDir:'src',jsx:'react-jsx',strict:true,skipLibCheck:true},include:['src']},null,2));
}
console.log('npm packages prepared',Object.values(pkgs).join(', '));
