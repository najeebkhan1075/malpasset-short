import React from "react";
import { Composition } from "remotion";
import { MalpassetShort, MALPASSET_FRAMES } from "./videos/malpasset/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="MalpassetShort" component={MalpassetShort} durationInFrames={MALPASSET_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
