import React from 'react';
import { Composition } from 'remotion';
import { Layout } from './components/Layout';
import { ProgressBar } from './components/ProgressBar';

const TemplatePlaceholder: React.FC = () => (
  <Layout variant="motion">
    <ProgressBar />
    <div style={{ fontSize: 56, fontWeight: 800 }}>Security Concept Explainer</div>
  </Layout>
);

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="TemplatePlaceholder"
        component={TemplatePlaceholder}
        durationInFrames={150}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
