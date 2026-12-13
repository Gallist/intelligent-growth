import React from "react";
import {registerRoot} from "remotion";
import {Root} from "./Video";
import {RootV2} from "./v2/RootV2";
const AllCompositions:React.FC=()=><><Root/><RootV2/></>;
registerRoot(AllCompositions);

