import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

// const ProtectedRoute = ({ children, allowedRoles }) => {
//   const { user, loading } = useAuth();

//   if (loading) {
//     return (
//       <div style={{
//         display: 'flex',
//         justifyContent: 'center',
//         alignItems: 'center',
//         minHeight: '100vh',
//         backgroundColor: '#F8F7F7'
//       }}>
//         <div style={{ textAlign: 'center' }}>
//           <div style={{
//             width: '50px',
//             height: '50px',
//             border: '5px solid #E29542',
//             borderTopColor: 'transparent',
//             borderRadius: '50%',
//             animation: 'spin 1s linear infinite',
//             margin: '0 auto 20px'
//           }}></div>
//           <p style={{ color: '#915F25', fontFamily: 'Playfair Display' }}>Загрузка...</p>
//         </div>
//         <style>{`
//           @keyframes spin {
//             to { transform: rotate(360deg); }
//           }
//         `}</style>
//       </div>
//     );
//   }

//   if (!user) {
//     return <Navigate to="/" replace />;
//   }

//   const role = user.user_type;

// if (allowedRoles && !allowedRoles.includes(role)) {
//   if (role === 'admin') {
//     return <Navigate to="/admin" replace />;
//   } else if (role === 'client') {
//     return <Navigate to="/client" replace />;
//   }
//   return <Navigate to="/" replace />;
// }
//   return children;
// };

// export default ProtectedRoute;

const ProtectedRoute = ({ children, allowedRoles }) => {
  const { user, loading } = useAuth();

  if (loading) return null;

  if (!user) {
    return <Navigate to="/" replace />;
  }

  const role = user.user_type;

  if (allowedRoles && !allowedRoles.includes(role)) {
    return <Navigate to={role === 'admin' ? '/admin' : '/client'} replace />;
  }

  return children;
};
export default ProtectedRoute;