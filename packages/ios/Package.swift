// swift-tools-version:5.9
import PackageDescription
let package=Package(name:"NezhaIcons",platforms:[.iOS(.v15)],products:[.library(name:"NezhaIcons",targets:["NezhaIcons"])],targets:[.target(name:"NezhaIcons",resources:[.process("Resources")])])
