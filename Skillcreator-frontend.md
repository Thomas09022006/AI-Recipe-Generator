---
name: skillcreator-frontend
description: Instructions for frontend development, including UI implementation, component design, state management, and API integration. Use when working on the frontend of the Skill-Creator project or similar web applications.
---

# Frontend Development Skill

This skill outlines the standards, workflows, and best practices for frontend development in the Skill-Creator project. focusing on modern, responsive, and performant web applications.

## When to use this skill

- Use this when creating new user interfaces or modifying existing ones.
- Use this when implementing client-side logic, routing, or state management.
- Use this when integrating backend APIs with the frontend.
- Use this when ensuring accessibility, responsiveness, and cross-browser compatibility.
- Use this when setting up or configuring frontend build tools and libraries.

## How to use it

### 1. Technology Stack

- **Core:** HTML5, CSS3, JavaScript (ES6+).
- **Framework:** React.js or Next.js (for SSR/SEO critical apps).
- **Language:** TypeScript is preferred for type safety.
- **Styling:** Tailwind CSS (v3+) for utility-first styling.
- **Build Tool:** Vite (for React apps) or Next.js CLI.
- **Package Manager:** npm or yarn.

### 2. Project Structure

Organize your source code (`src`) logically:
- `components/`: Reusable UI components (e.g., `Button`, `Header`, `Card`).
- `pages/` (Next.js) or `views/` (React): Page-level components corresponding to routes.
- `hooks/`: Custom React hooks for shared logic.
- `context/` or `store/`: Global state management setup (Context API, Redux, Zustand).
- `services/` or `api/`: API integration modules (using `axios` or `fetch`).
- `styles/`: Global styles and Tailwind configuration.
- `utils/`: Helper functions and constants.
- `types/`: Shared TypeScript interfaces and types.

### 3. Component Design

- **Functional Components:** Use functional components with Hooks strictly. Avoid class components.
- **Props:** Define clear interfaces for component props. Destructure props for readability.
- **Single Responsibility:** Each component should do one thing well. Break down complex UIs into smaller sub-components.
- **Reusability:** Design components to be reusable where possible (e.g., generic `Button` vs. specific `SubmitButton`).

### 4. Styling Guidelines (Tailwind CSS)

- **Utility-First:** Use Tailwind utility classes directly in JSX/TSX.
- **Configuration:** Customize `tailwind.config.js` for project-specific colors, fonts, and breakpoints.
- **Responsiveness:** Use prefix modifiers (e.g., `md:flex`, `lg:w-1/2`) to build mobile-first responsive layouts.
- **Consistency:** adhere to a consistent color palette and spacing scale defined in the theme.

### 5. State Management

- **Local State:** Use `useState` for component-level state.
- **Complex State:** Use `useReducer` for complex state logic within a component.
- **Global State:** Use Context API for simple global state (e.g., theme, user session). Use libraries like Redux Toolkit or Zustand for complex application state.
- **Server State:** Use libraries like React Query (TanStack Query) or SWR for managing async server state and caching.

### 6. API Integration

- **Centralized Service:** Create a dedicated service layer (e.g., `api/client.js`) to handle HTTP requests.
- **Interceptors:** Use interceptors for handling authentication tokens and global error handling.
- **Type Safety:** Define response types to ensure data consistency.
- **Error Handling:** Implement robust error handling in the UI (loading spinners, error toasts/messages).

### 7. Performance & Optimization

- **Code Splitting:** Lazy load routes and heavy components using `React.lazy` and `Suspense` or Next.js dynamic imports.
- **Image Optimization:** Use modern image formats (WebP) and proper sizing/loading attributes.
- **Memoization:** Use `useMemo` and `useCallback` judiciously to prevent unnecessary re-renders.

### 8. Accessibility (a11y)

- Use semantic HTML elements (e.g., `<main>`, `<nav>`, `<article>`, `<button>`).
- Provide `alt` text for all images.
- Ensure sufficient color contrast.
- Use ARIA attributes only when semantic HTML is insufficient.
- Ensure keyboard navigability for interactive elements.

### 9. Code Quality & Workflow

- **Linting:** Use ESLint with a standard config (e.g., `eslint-config-react-app` or `airbnb`).
- **Formatting:** Use Prettier for consistent code formatting.
- **Version Control:** Commit often with clear, descriptive messages. Use feature branches.
- **Review:** Perform code reviews focusing on logic, style, and potential bugs.

## Resources

- [React Documentation](https://react.dev)
- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [MDN Web Docs](https://developer.mozilla.org)
