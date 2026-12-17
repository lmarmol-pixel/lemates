import katex from 'katex';
import 'katex/dist/katex.min.css';
// Matemática siempre con KaTeX
export const Tex: React.FC<{tex: string}> = ({tex}) => (
  <span dangerouslySetInnerHTML={{__html: katex.renderToString(tex, {throwOnError: false})}} />
);
