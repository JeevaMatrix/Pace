export default function Card({ title, icon, action, children, className = "" }) {
  return (
    <div className={`panel p-6 animate-rise ${className}`}>
      {(title || action) && (
        <div className="flex items-center justify-between mb-5 gap-3">
          {title && (
            <div className="flex items-center gap-2 text-[14px] font-semibold text-paper-hi">
              {icon}
              {title}
            </div>
          )}
          {action}
        </div>
      )}
      {children}
    </div>
  );
}
