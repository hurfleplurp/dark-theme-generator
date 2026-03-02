import { useState } from 'react';
import { CATEGORY_TAGS, MORAL_LABELS } from './themes';
import { generatePrompt } from './generator';
import type { Biases } from './generator';
import './index.css';

function App() {
  const [biases, setBiases] = useState<Biases>({
    power_structure: 'Completely Random',
    relationship_dynamic: 'Completely Random',
    moral_decay: 'Completely Random',
    setting_modifier: 'Completely Random',
  });

  const [targetMoral, setTargetMoral] = useState<number>(3);
  const [promptResult, setPromptResult] = useState<string>('');
  const [copied, setCopied] = useState(false);

  const categories = Object.keys(CATEGORY_TAGS);

  const handleGenerate = () => {
    const result = generatePrompt(biases, targetMoral);
    setPromptResult(result);
    setCopied(false);
  };

  const handleCopy = () => {
    if (!promptResult) return;
    navigator.clipboard.writeText(promptResult);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleBiasChange = (field: keyof Biases, value: string) => {
    setBiases(prev => ({ ...prev, [field]: value }));
  };

  return (
    <div className="app-container">
      <header>
        <h1>Dark Theme Generator</h1>
        <p className="subtitle">Configure your biases and moral alignment</p>
      </header>

      <div className="grid-controls">
        <div className="control-group">
          <label>Power Structure Bias</label>
          <select
            value={biases.power_structure}
            onChange={(e) => handleBiasChange('power_structure', e.target.value)}
          >
            {categories.map(cat => <option key={`power_${cat}`} value={cat}>{cat}</option>)}
          </select>
        </div>

        <div className="control-group">
          <label>Relationship Dynamic Bias</label>
          <select
            value={biases.relationship_dynamic}
            onChange={(e) => handleBiasChange('relationship_dynamic', e.target.value)}
          >
            {categories.map(cat => <option key={`rel_${cat}`} value={cat}>{cat}</option>)}
          </select>
        </div>

        <div className="control-group">
          <label>Moral Decay Bias</label>
          <select
            value={biases.moral_decay}
            onChange={(e) => handleBiasChange('moral_decay', e.target.value)}
          >
            {categories.map(cat => <option key={`moral_${cat}`} value={cat}>{cat}</option>)}
          </select>
        </div>

        <div className="control-group">
          <label>Setting Bias</label>
          <select
            value={biases.setting_modifier}
            onChange={(e) => handleBiasChange('setting_modifier', e.target.value)}
          >
            {categories.map(cat => <option key={`set_${cat}`} value={cat}>{cat}</option>)}
          </select>
        </div>
      </div>

      <div className="slider-group">
        <div className="slider-header">
          <label>Moral Alignment Slider</label>
          <span className="moral-value">{MORAL_LABELS[targetMoral]}</span>
        </div>
        <input
          type="range"
          min="1"
          max="5"
          step="1"
          value={targetMoral}
          onChange={(e) => setTargetMoral(parseInt(e.target.value))}
        />
      </div>

      <button className="generate-btn" onClick={handleGenerate}>
        Generate Theme Prompt
      </button>

      <div className="output-container">
        {promptResult ? (
          <>
            <button className="copy-btn" onClick={handleCopy}>
              {copied ? 'Copied!' : 'Copy Text'}
            </button>
            <p className="output-text">{promptResult}</p>
          </>
        ) : (
          <p className="output-placeholder">Generated prompt will appear here...</p>
        )}
      </div>
    </div>
  );
}

export default App;
