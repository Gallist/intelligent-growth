import {Config} from "@remotion/cli/config";
import path from "path";
Config.setBinariesDirectory(path.join(process.cwd(),"binaries"));
Config.setConcurrency(1);
