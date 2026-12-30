/**
 * Normalize common LaTeX delimiters in stored/generated Markdown so
 * remark-math + rehype-katex can render them reliably.
 *
 * Supported inputs: \( ... \), \[ ... \], and $$ ... $$ (including formulas
 * written with the opening delimiter on the same line as the expression).
 */
export function normalizeMath(markdown: string): string {
  const parts = markdown.split(/(```[\s\S]*?```)/g);
  return parts
    .map((part, index) => {
      if (index % 2 === 1) return part;
      let value = part.replace(
        /\\\[([\s\S]*?)\\\]/g,
        (_, inner: string) => `\n\n$$\n${inner.trim()}\n$$\n\n`
      );
      value = value.replace(
        /\\\(([\s\S]*?)\\\)/g,
        (_, inner: string) => `$${inner.trim()}$`
      );
      value = value.replace(
        /\$\$([\s\S]*?)\$\$/g,
        (_, inner: string) => `\n\n$$\n${inner.trim()}\n$$\n\n`
      );
      return value;
    })
    .join("");
}
