document.addEventListener('DOMContentLoaded', () => {
    // ─── CUSTOM CURSOR ───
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

    // ─── AURORA & PARTICLE NETWORK BACKGROUND ───
    const canvas = document.getElementById('mercury-canvas');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    
    let width, height;
    function resize() {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
    }
    window.addEventListener('resize', resize);
    resize();

    // Particles Data
    const particles = [];
    const particleCount = Math.floor(window.innerWidth / 18); // Dynamic count for balance
    
    for (let i = 0; i < particleCount; i++) {
        particles.push({
            x: Math.random() * width,
            y: Math.random() * height,
            vx: (Math.random() - 0.5) * 0.6,
            vy: (Math.random() - 0.5) * 0.6,
            radius: Math.random() * 1.5 + 0.5
        });
    }

    // Aurora Orbs Data
    const orbs = [
        { x: width * 0.2, y: height * 0.3, radius: width * 0.45, color: 'rgba(59, 130, 246, 0.08)', vx: 0.15, vy: 0.1 },
        { x: width * 0.8, y: height * 0.7, radius: width * 0.55, color: 'rgba(30, 58, 138, 0.12)', vx: -0.1, vy: -0.15 },
        { x: width * 0.5, y: height * 0.5, radius: width * 0.35, color: 'rgba(96, 165, 250, 0.05)', vx: 0.08, vy: -0.1 }
    ];

    function renderBackground() {
        ctx.clearRect(0, 0, width, height);

        // 1. Draw Aurora Orbs
        orbs.forEach(orb => {
            orb.x += orb.vx;
            orb.y += orb.vy;

            // Bounce off outer boundary gently
            if (orb.x < -orb.radius || orb.x > width + orb.radius) orb.vx *= -1;
            if (orb.y < -orb.radius || orb.y > height + orb.radius) orb.vy *= -1;

            const gradient = ctx.createRadialGradient(orb.x, orb.y, 0, orb.x, orb.y, orb.radius);
            gradient.addColorStop(0, orb.color);
            gradient.addColorStop(1, 'rgba(0, 0, 0, 0)');
            
            ctx.fillStyle = gradient;
            ctx.beginPath();
            ctx.arc(orb.x, orb.y, orb.radius, 0, Math.PI * 2);
            ctx.fill();
        });

        // 2. Draw Particle Network
        ctx.lineWidth = 0.5;
        for (let i = 0; i < particles.length; i++) {
            const p = particles[i];
            
            // Move
            p.x += p.vx;
            p.y += p.vy;

            // Constrain
            if (p.x < 0) p.x = width;
            if (p.x > width) p.x = 0;
            if (p.y < 0) p.y = height;
            if (p.y > height) p.y = 0;

            // Interactive mouse repelling
            const dx = mx - p.x;
            const dy = my - p.y;
            const distToMouse = Math.sqrt(dx * dx + dy * dy);
            
            if (distToMouse < 200) {
                p.x -= dx * 0.015;
                p.y -= dy * 0.015;
            }

            // Draw particle point
            ctx.fillStyle = 'rgba(255, 255, 255, 0.6)';
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fill();

            // Draw vector connections
            for (let j = i + 1; j < particles.length; j++) {
                const p2 = particles[j];
                const dx2 = p.x - p2.x;
                const dy2 = p.y - p2.y;
                const dist2 = Math.sqrt(dx2 * dx2 + dy2 * dy2);

                if (dist2 < 120) {
                    // Opacity fades linearly based on distance
                    const opacity = (1 - dist2 / 120) * 0.35;
                    ctx.strokeStyle = `rgba(96, 165, 250, ${opacity})`;
                    ctx.beginPath();
                    ctx.moveTo(p.x, p.y);
                    ctx.lineTo(p2.x, p2.y);
                    ctx.stroke();
                }
            }
        }

        requestAnimationFrame(renderBackground);
    }
    
    // Slight delay buffer to guarantee CSS loaded dimensions
    setTimeout(() => {
        resize();
        renderBackground();
    }, 50);
});
