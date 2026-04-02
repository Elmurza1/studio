document.addEventListener('DOMContentLoaded', () => {
    const ball = document.getElementById('accent-ball');
    if (!ball) return;

    // Intro timeline
    setTimeout(() => {
        // Trigger CSS bounce animation
        ball.classList.add('ball-intro-anim');
        
        // Listen for animation end
        setTimeout(() => {
            // Read final computed position relative to viewport
            const rect = ball.getBoundingClientRect();
            
            // Switch to fixed to persist across scroll
            ball.style.animation = 'none';
            ball.classList.remove('ball-intro-anim');
            
            ball.style.position = 'fixed';
            ball.style.top = `${rect.top}px`;
            ball.style.left = `${rect.left}px`;
            ball.style.margin = '0'; // neutralize original offset margins
            
            const startY = rect.top;
            const startX = rect.left;

            // Bind Scroll Parallax
            window.addEventListener('scroll', () => {
                const scrollY = window.scrollY;
                const maxScroll = document.body.scrollHeight - window.innerHeight;
                
                // Safeguard against division by zero
                const progress = maxScroll > 0 ? (Math.min(scrollY, maxScroll) / maxScroll) : 0;
                
                // Target Y: The ball rolls down the viewport as you scroll the page
                // Starts at its resting stair (startY) and rolls down to 100px above bottom
                const travelY = (window.innerHeight - startY - 100) * progress;
                
                // Target X: A sine wave creating an organic rolling curve between sections
                // It completes 2 full sine waves (4 PI) across the height of the site
                const wave = Math.sin(progress * Math.PI * 6); 
                const travelX = wave * (window.innerWidth * 0.15); // Swerves 15vw left and right
                
                // Rotation based on scroll distance for natural rolling effect
                const rotate = scrollY * 0.4;
                
                ball.style.transform = `translate(${travelX}px, ${travelY}px) rotate(${rotate}deg)`;
            });
            
        }, 3000); // Align with ballBounceDown duration -> 3s
    }, 800); // Wait for the intro black screen to fade out

    // Cursor Ring tracking (Re-implemented since we removed webgl.js)
    const dot = document.querySelector('.cursor-dot');
    const ring = document.querySelector('.cursor-ring');
    let mx = window.innerWidth/2, my = window.innerHeight/2;
    let rx = mx, ry = my;

    document.addEventListener('mousemove', e => { mx = e.clientX; my = e.clientY; });
    if(dot && ring) {
        document.addEventListener('mouseenter', () => { dot.style.opacity = 1; ring.style.opacity = 1; });

        function animateCursor() {
            dot.style.left = mx + 'px';
            dot.style.top  = my + 'px';
            rx += (mx - rx) * 0.12;
            ry += (my - ry) * 0.12;
            ring.style.left = rx + 'px';
            ring.style.top  = ry + 'px';
            requestAnimationFrame(animateCursor);
        }
        animateCursor();

        document.querySelectorAll('a, button, .interactive-hover, .metal-card, .blog-card, .case-card, .faq-item').forEach(el => {
            el.addEventListener('mouseenter', () => {
                ring.style.width = '70px'; ring.style.height = '70px';
                ring.style.borderColor = 'rgba(240,240,240,0.8)';
            });
            el.addEventListener('mouseleave', () => {
                ring.style.width = '42px'; ring.style.height = '42px';
                ring.style.borderColor = 'rgba(192,192,192,0.3)';
            });
        });
    }
});
