import {Config} from "@remotion/cli/config";
import path from "path";
Config.setBinariesDirectory(path.join(process.cwd(), "build", "binaries"));
Config.setConcurrency(4);
Config.setSampleRate(48000);
